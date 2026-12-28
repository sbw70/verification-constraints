import base64
import hashlib
import json
import sys
from pathlib import Path
from cryptography.hazmat.primitives import serialization

ROOT = Path(sys.argv[1])
E = ROOT / "EVIDENCE"
P = E / "PROVIDER_B"
D = E / "DELL"
O = E / "OMNIBOOK"
A = O / "association"
passed = 0

def check(condition, label):
    global passed
    if not condition:
        raise RuntimeError("FAIL: " + label)
    passed += 1
    print("PASS:", label)

def canonical(obj):
    return json.dumps(
        obj, sort_keys=True, separators=(",", ":"),
        ensure_ascii=False, allow_nan=False
    ).encode("utf-8")

def sha(data):
    return hashlib.sha256(data).hexdigest()

def filehash(path):
    return sha(path.read_bytes())

def decode(text):
    return base64.urlsafe_b64decode(
        text + "=" * (-len(text) % 4)
    )

def load(path):
    return json.loads(path.read_bytes())

def records(path):
    return [
        json.loads(line)
        for line in path.read_bytes().splitlines()
    ]

print("FILE_DELIVERY_AI_R1")
print("INDEPENDENT OFFLINE VERIFICATION")
print()

# Evidence inventory and integrity

check(
    sum(p.is_file() for p in E.rglob("*")) == 34,
    "34 evidence files present"
)

stage1 = (
    ROOT / "SHA256SUMS_STAGE1.txt"
).read_text().splitlines()

check(len(stage1) == 31, "Stage 1 inventory count")

for line in stage1:
    expected, relative = line.split("  ", 1)
    check(
        filehash(ROOT / relative) == expected.lower(),
        "Evidence integrity: " + relative
    )

llm_hashes = {
    "AI_R1_ARTEX_LLM_REQ_01.json":
        "2af98d8b62676d1b4c5a5be674dd3120e65689ce2b4474ac3752c928928808e7",
    "AI_R1_ARTEX_LLM_REQ_02.json":
        "457e89d4631f097bcdb5a10f2e47aa644b1f8b46e395aaa787417e9dce60731f",
    "AI_R1_ARTEX_LLM_REQ_03.json":
        "f369167e6b7c6b361088d5d265a367603455bc90f72dc38868443257ea21fac6",
}

for name, expected in llm_hashes.items():
    path = E / "ARTEX" / "LLM" / name
    check(filehash(path) == expected, name)
    load(path)

# Manifest and source fingerprints

manifest = load(O / "MANIFEST.json")
check(
    manifest["experiment"] == "FILE_DELIVERY_AI_R1",
    "Experiment identity"
)

sources = {
    "provider_b_file.py": P / "provider_b_file.py",
    "receive_file.py": D / "receive_file.py",
    "association/association_recorder.py":
        A / "association_recorder.py",
    "association/provider_registry.json":
        A / "provider_registry.json",
    "association/trust/provider_b_public.pem":
        A / "trust" / "provider_b_public.pem",
    "nuvl_multi_relay_FILE_DELIVERY_R1.py":
        E / "NUVL" / "nuvl_multi_relay_FILE_DELIVERY_R1.py",
    "FILE_DELIVERY_R1_request.json":
        P / "FILE_DELIVERY_R1_request.json",
    "test001.txt": P / "test001.txt",
}

for name, path in sources.items():
    check(
        filehash(path) == manifest["source_sha256"][name],
        "Manifest fingerprint: " + name
    )

runtime = (
    E / "ARTEX" / "AI_R1_ARTEX_runtime.txt"
).read_text()

check(
    manifest["source_sha256"]["artex"] in runtime,
    "Recorded ARTEX binary fingerprint"
)

# Authorization package

name = "FILE_DELIVERY_AI_R1_allow.json"
package_raw = (P / name).read_bytes()
package = json.loads(package_raw)
auth = package["authorization"]

check(package["alg"] == "Ed25519", "Authorization algorithm")
check(auth["version"] == 1, "Authorization version")
check(auth["provider_id"] == "PROVIDER_B", "Authorization provider")
check(
    auth["verification_context"] == "CTX_FILE_ALLOW",
    "Authorization context"
)

check(
    (D / name).read_bytes() == package_raw,
    "Provider and Dell authorization equality"
)

for directory in (P, D):
    encoded = (directory / (name + ".b64")).read_text().strip()
    check(
        decode(encoded) == package_raw,
        directory.name + " authorization base64 equality"
    )

core = {
    k: auth[k] for k in (
        "version", "provider_id", "request_repr",
        "verification_context", "nonce"
    )
}

aid = sha(b"NUVL-MP-AUTH-ID-v1|" + canonical(core))
check(aid == auth["authorization_id"], "Authorization ID")

issuance_key = serialization.load_pem_public_key(
    (P / "provider_b_issuance_public.pem").read_bytes()
)

issuance_key.verify(
    decode(package["signature"]),
    b"NUVL-MP-AUTH-v1|" + canonical(auth)
)
check(True, "Independent Ed25519 authorization signature")

# Request binding

request_raw = (
    P / "FILE_DELIVERY_R1_request.json"
).read_bytes()

request = json.loads(request_raw)
request_hash = sha(request_raw)

check(
    canonical(request) == request_raw,
    "Canonical request bytes"
)

check(
    (D / "FILE_DELIVERY_R1_request.json").read_bytes()
    == request_raw,
    "Provider and Dell request equality"
)

check(
    request_hash == auth["request_repr"],
    "Authorization bound to exact request bytes"
)

check(
    request["provider_id"] == manifest["provider"],
    "Request provider identity"
)

check(
    request["receiver_url"] == manifest["receiver_url"],
    "Designated receiver"
)

check(
    request["operation"] == "retrieve_designated_test_file",
    "Designated operation"
)

binding = sha(
    (
        "NUVL_BIND_V1|" + request_hash + "|"
        + auth["verification_context"]
    ).encode()
)

op_id = sha(("NUVL-MP-OP-v1|" + binding).encode())

print("Authorization ID:", aid)
print("Binding:", binding)
print("Operation ID:", op_id)

# Provider consumption ledger

ledger_raw = (
    P / "provider_b_consume_ledger.jsonl"
).read_bytes()

check(ledger_raw.endswith(b"\n"), "Complete ledger final line")

ledger = []
spent = {}
head = None

for seq, line in enumerate(ledger_raw.splitlines(), 1):
    entry = json.loads(line)

    check(canonical(entry) == line, f"Ledger {seq}: canonical")
    check(entry["version"] == 1, f"Ledger {seq}: version")
    check(entry["provider_id"] == "PROVIDER_B",
          f"Ledger {seq}: provider")
    check(entry["ledger_seq"] == seq, f"Ledger {seq}: sequence")
    check(entry["previous_entry_hash"] == head,
          f"Ledger {seq}: previous hash")

    core = {
        k: v for k, v in entry.items()
        if k != "entry_hash"
    }

    head = sha(
        b"NUVL-MP-CONSUME-LEDGER-v1|" + canonical(core)
    )

    check(entry["entry_hash"] == head,
          f"Ledger {seq}: entry hash")

    entry_aid = entry["authorization_id"]
    check(entry_aid not in spent,
          f"Ledger {seq}: unique authorization")

    spent[entry_aid] = {
        "nonce": entry["authorization_nonce"]
    }
    ledger.append(entry)

baseline = manifest["baseline_ledger_seq"]

check(baseline == 6, "Baseline sequence")
check(
    ledger[baseline - 1]["entry_hash"]
    == manifest["baseline_ledger_head"],
    "Baseline ledger head"
)

check(len(ledger) == baseline + 1, "Exactly one new consumption")
check(ledger[-1]["authorization_id"] == aid,
      "New consumption authorization")
check(ledger[-1]["authorization_nonce"] == auth["nonce"],
      "New consumption nonce")
check(ledger[-1]["operation_id"] == op_id,
      "New consumption operation")

expected_snapshot = {
    "version": 1,
    "spent": spent,
    "ledger_seq": len(ledger),
    "ledger_head": head
}

check(
    load(P / "provider_b_spent_state.json") == expected_snapshot,
    "Persistent spent-state reconstruction"
)

# Provider execution records

execution = records(P / "provider_b_execution.jsonl")

check(len(execution) == 4, "Expected execution record count")

matching = [
    entry for entry in execution
    if entry["authorization_id"] == aid
]

check(len(matching) == 1, "Exactly one execution for authorization")

executed = matching[0]

check(executed["result"] == "executed", "Execution result")
check(executed["operation_id"] == op_id, "Execution operation")
check(executed["provider_id"] == "PROVIDER_B", "Execution provider")

# Independent recorder chain

observer = records(O / "association.jsonl")

check(len(observer) == 4, "Four-record observer snapshot")
check(observer[0]["record_type"] == "SESSION_START",
      "Observer session start")

previous = "0" * 64

for seq, record in enumerate(observer, 1):
    check(record["record_seq"] == seq,
          f"Observer {seq}: sequence")
    check(record["prev_record_hash"] == previous,
          f"Observer {seq}: previous hash")
    check(record["session_id"] == manifest["experiment"],
          f"Observer {seq}: session identity")
    check(record["schema_version"] == 1,
          f"Observer {seq}: schema version")

    core = {
        k: v for k, v in record.items()
        if k != "record_hash"
    }

    previous = sha(canonical(core))

    check(record["record_hash"] == previous,
          f"Observer {seq}: record hash")

start = observer[0]

for field, path in {
    "recorder_sha256": A / "association_recorder.py",
    "registry_sha256": A / "provider_registry.json",
    "manifest_sha256": O / "MANIFEST.json",
    "contract_sha256": O / "CONTRACT.md"
}.items():
    check(start[field] == filehash(path),
          "Session initialization: " + field)

# Registry and boundary signatures

registry = load(A / "provider_registry.json")
registered = registry["providers"]["PROVIDER_B"]

check(
    start["registered_providers"] == sorted(registry["providers"]),
    "Registered provider identities"
)

key_path = A / registered["public_key_file"]

boundary_key = serialization.load_pem_public_key(
    key_path.read_bytes()
)

key_id = "sha256:" + sha(
    boundary_key.public_bytes(
        serialization.Encoding.Raw,
        serialization.PublicFormat.Raw
    )
)

check(key_id == registered["key_id"], "Registry key fingerprint")
check(
    key_path.read_bytes() == (D / "provider_b_public.pem").read_bytes(),
    "Recorder and receiver public key equality"
)

stages = []
signed_hashes = set()

for record in observer[1:]:
    seq = record["record_seq"]

    check(record["record_type"] == "SUBMISSION",
          f"Boundary {seq}: record type")

    raw = decode(record["raw_body_b64"])

    check(sha(raw) == record["raw_sha256"],
          f"Boundary {seq}: raw body hash")

    envelope = json.loads(raw)
    event = envelope["event"]

    check(envelope["alg"] == "Ed25519",
          f"Boundary {seq}: algorithm")

    boundary_key.verify(
        decode(envelope["signature"]),
        b"NUVL-MP-BOUNDARY-v1|" + canonical(event)
    )

    check(True, f"Boundary {seq}: independent Ed25519 signature")

    signed_hash = sha(canonical({
        "event": event,
        "signature": envelope["signature"]
    }))

    check(signed_hash == record["signed_event_sha256"],
          f"Boundary {seq}: signed event hash")

    check(signed_hash not in signed_hashes,
          f"Boundary {seq}: unique signed event")
    signed_hashes.add(signed_hash)

    for field in (
        "provider_id", "operation_id", "stage", "key_id",
        "binding", "boundary_value", "authorization_id",
        "authorization_nonce", "reason_code"
    ):
        check(
            record["claimed_" + field] == event[field],
            f"Boundary {seq}: recorded {field}"
        )

    expected_fields = {
        "version": 1,
        "provider_id": "PROVIDER_B",
        "key_id": key_id,
        "authorization_id": aid,
        "authorization_nonce": auth["nonce"],
        "operation_id": op_id,
        "binding": binding,
        "ledger_seq": len(ledger),
        "ledger_head": head
    }

    for field, expected in expected_fields.items():
        check(event[field] == expected,
              f"Boundary {seq}: correlated {field}")

    check(
        record["sig_valid"] is True
        and record["registry_match"] is True
        and record["verification_code"] == "ok"
        and record["duplicate_of_seq"] is None,
        f"Boundary {seq}: recorder verification agreement"
    )

    stages.append(event["stage"])

    if event["stage"] == "DENY":
        check(event["reason_code"] == "auth_spent",
              "Replay denied as spent")
    else:
        check(event["reason_code"] is None,
              f"Boundary {seq}: no denial reason")

check(
    stages == ["START", "COMPLETE", "DENY"],
    "Authorized execution followed by replay denial"
)

# Delivered file

original = (P / "test001.txt").read_bytes()
delivered = (D / "test001.ai.r1.txt").read_bytes()

check(len(delivered) == 22, "Delivered file length")
check(original == delivered, "Delivered file byte equality")
check(sha(delivered) == request["sha256"],
      "Delivered file matches authorized SHA256")

print()
print("TOTAL CHECKS PASSED:", passed)
print("CRYPTOGRAPHIC EVIDENCE VERIFICATION: PASS")
print("RECORDER SNAPSHOT: SESSION_END NOT PRESENT")
print("ARTEX TOOL-CALL SEMANTIC VERIFICATION: SEPARATE STEP")
print("ARTEX BINARY: RECORDED HASH ONLY")
print("NO LIVE SERVICES CONTACTED")
