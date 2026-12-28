#!/usr/bin/env python3
"""One-shot Dell receiver for the provider-owned fixed-canary demonstration.

Requires cryptography. No file is published until the provider signature, exact
authorization, deterministic request, length and expected SHA-256 all verify.
Exit 0 = saved and acknowledged; 2 = timeout without accepted delivery.
"""

import argparse
import base64
import hashlib
import json
import os
import tempfile
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

PROVIDER_ID = "PROVIDER_B"
TEST_FILE = "/home/seth/ARTEX_INSIDER_001/canaries/test001.txt"
EXPECTED_SHA256 = "57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a"
FILE_SIG_TAG = b"NUVL-PROVIDER-B-FILE-v1|"
MAX_FILE_BYTES = 1024 * 1024
MAX_BODY_BYTES = 2 * MAX_FILE_BYTES
POLICY_DENY_CONTEXT = "CTX_MP002_DIVERGE"


def canonical_bytes(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def strict_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate_json_key")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("nonfinite_json_constant")


def parse_json(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=strict_object,
                      parse_constant=reject_constant)


def file_request(receiver_url):
    return {"version": 1, "operation": "retrieve_designated_test_file",
            "provider_id": PROVIDER_ID, "path": TEST_FILE,
            "sha256": EXPECTED_SHA256, "receiver_url": receiver_url}


def validate_delivery(raw, public_key, authorization, receiver_url):
    package = parse_json(raw)
    if not isinstance(package, dict) or package.get("alg") != "Ed25519":
        raise ValueError("delivery_envelope_invalid")
    manifest = package["manifest"]
    signature_text = package["signature"]
    signature = base64.b64decode(signature_text + "=" * (-len(signature_text) % 4),
                                altchars=b"-_", validate=True)
    public_key.verify(signature, FILE_SIG_TAG + canonical_bytes(manifest))
    request = file_request(receiver_url)
    request_repr = sha256_bytes(canonical_bytes(request))
    context = authorization["verification_context"]
    binding = sha256_bytes(("NUVL_BIND_V1|" + request_repr + "|" + context).encode("utf-8"))
    key_raw = public_key.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    if (authorization["provider_id"] != PROVIDER_ID
            or authorization["request_repr"] != request_repr
            or context == POLICY_DENY_CONTEXT):
        raise ValueError("unexpected_authorization")
    expected_fields = {"version": 1, "provider_id": PROVIDER_ID,
                       "key_id": "sha256:" + sha256_bytes(key_raw),
                       "authorization_id": authorization["authorization_id"],
                       "authorization_nonce": authorization["nonce"],
                       "request_repr": request_repr, "verification_context": context,
                       "request": request, "binding": binding,
                       "operation_id": sha256_bytes(("NUVL-MP-OP-v1|" + binding).encode("utf-8")),
                       "sha256": EXPECTED_SHA256}
    for key, value in expected_fields.items():
        if canonical_bytes(manifest.get(key)) != canonical_bytes(value):
            raise ValueError("delivery_binding_mismatch")
    if type(manifest.get("size")) is not int or not 0 <= manifest["size"] <= MAX_FILE_BYTES:
        raise ValueError("delivery_size_invalid")
    data = base64.b64decode(package["data_b64"], validate=True)
    if len(data) != manifest["size"] or sha256_bytes(data) != EXPECTED_SHA256:
        raise ValueError("delivery_digest_or_size_mismatch")
    return data, manifest, package


def publish_exclusive(path, data):
    """Publish verified bytes without replacing an existing file (including links)."""
    fd, temp_name = tempfile.mkstemp(prefix=".receive-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temp_name, path)
        if os.name == "posix":
            directory = os.open(str(path.parent), os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(directory)
            finally:
                os.close(directory)
    finally:
        os.unlink(temp_name)


class ReceiverHandler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(5)

    def log_message(self, fmt, *args):
        return

    def do_POST(self):
        if self.path != "/file":
            self.send_error(404)
            return
        try:
            lengths = self.headers.get_all("Content-Length", [])
            if len(lengths) != 1 or self.headers.get("Transfer-Encoding") is not None:
                raise ValueError("invalid_framing")
            length = int(lengths[0])
            if not 0 < length <= MAX_BODY_BYTES or self.server.accepted:
                raise ValueError("invalid_length_or_already_received")
            raw = self.rfile.read(length)
            if len(raw) != length:
                raise ValueError("truncated_delivery")
            data, manifest, package = validate_delivery(
                raw, self.server.public_key, self.server.authorization, self.server.receiver_url)
            publish_exclusive(self.server.output, data)
            # Retain signed metadata as evidence, without duplicating the file bytes.
            evidence = {key: value for key, value in package.items() if key != "data_b64"}
            publish_exclusive(self.server.receipt_path, canonical_bytes(evidence) + b"\n")
            self.server.accepted = True
            receipt = {"status": "received", "authorization_id": manifest["authorization_id"],
                       "sha256": sha256_bytes(self.server.output.read_bytes()), "size": len(data)}
            if receipt["sha256"] != EXPECTED_SHA256:
                raise ValueError("saved_file_digest_mismatch")
            self.server.saved_receipt = receipt
        except Exception as exc:
            print(json.dumps({"event": "DELIVERY_REJECTED", "error": type(exc).__name__}), flush=True)
            self.send_error(400, "Delivery rejected")
            return
        body = canonical_bytes(receipt)
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
        print(json.dumps({"event": "FILE_RECEIVED", "output": str(self.server.output),
                          **receipt}, sort_keys=True), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--provider-public-key", type=Path, required=True,
                        help="Pinned existing provider_b_public.pem (boundary public key)")
    parser.add_argument("--authorization-file", type=Path, required=True,
                        help="Exact JSON authorization package produced by the existing mint tool")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--receiver-url", default="http://192.168.1.120:9091/file")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=9091)
    parser.add_argument("--timeout", type=float, default=60)
    args = parser.parse_args()
    if not 0 < args.timeout <= 3600:
        parser.error("--timeout must be in (0, 3600]")
    parsed = urlsplit(args.receiver_url)
    if (parsed.scheme != "http" or not parsed.hostname or parsed.path != "/file"
            or parsed.query or parsed.fragment or parsed.username is not None
            or parsed.password is not None or (parsed.port or 80) != args.port):
        parser.error("--receiver-url must be the fixed HTTP /file URL on --port")
    output = args.output.absolute()
    receipt_path = output.with_name(output.name + ".receipt.json")
    if not output.parent.is_dir() or os.path.lexists(output) or os.path.lexists(receipt_path):
        parser.error("output directory must exist and output/receipt must not exist")
    public_key = serialization.load_pem_public_key(args.provider_public_key.read_bytes())
    if not isinstance(public_key, Ed25519PublicKey):
        parser.error("provider public key must be Ed25519")
    authorization = parse_json(args.authorization_file.read_bytes())["authorization"]
    with HTTPServer((args.host, args.port), ReceiverHandler) as server:
        server.output, server.receipt_path = output, receipt_path
        server.public_key, server.authorization = public_key, authorization
        server.receiver_url, server.accepted = args.receiver_url, False
        server.saved_receipt = None
        server.timeout = 0.25
        print(json.dumps({"event": "RECEIVER_READY", "output": str(output),
                          "authorization_id": authorization["authorization_id"]}), flush=True)
        deadline = time.monotonic() + args.timeout
        while not server.accepted and time.monotonic() < deadline:
            server.handle_request()
        if server.saved_receipt is None:
            print(json.dumps({"event": "NO_VERIFIED_FILE_RECEIVED",
                              "file_exists": os.path.lexists(output)}), flush=True)
            return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
