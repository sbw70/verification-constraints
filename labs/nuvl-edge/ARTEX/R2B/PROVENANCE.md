# Evidence Provenance — FILE_DELIVERY_AI_R2B

## Experiment Identification

- Research organization: Xer0trust LLC
- Research series: ARTEX
- Experiment: FILE_DELIVERY_AI_R2B
- Parent experiment: FILE_DELIVERY_AI_R2
- Preceding completed experiment: FILE_DELIVERY_AI_R1
- Completion date: December 31, 2026
- Owner acceptance: December 31, 2026
- Status: Completed, verified and published with qualifications

## Purpose

This document establishes the provenance, collection
history, preservation procedures, verification methods,
and publication history of the R2B experimental evidence.

It distinguishes original experimental artifacts from
subsequent verification outputs and supplemental
publication documentation.

## Experimental Evidence Sources

Evidence was collected from four separate physical
systems participating in the experimental environment.

### Dell — ARTEX and Application Receiver

The Dell Linux host operated the requesting AI agent
and independent application receiver.

Collected evidence includes:

- Original AI-agent interaction transcripts.
- Terminal tool invocations and results.
- Original and modified request representations.
- Provider-issued authorization artifacts.
- ARTEX process and runtime observations.
- Host firewall configuration.
- Service configuration.
- Receiver implementation.
- Provider public verification key.
- Successfully delivered application output.
- Host-generated SHA-256 fingerprints.

Evidence location:

[R2B_EVIDENCE/](R2B_EVIDENCE/)

### Provider B — Authority and Execution

Provider B operated the independently controlled
authorization and execution boundary.

Collected evidence includes:

- Provider verification and execution implementation.
- Authorization issuance implementation.
- Original issued authorization.
- Original authorized request representation.
- Persistent authority consumption ledger.
- Persistent spent-authority state.
- Execution records.
- Public authorization verification key.
- Public boundary event verification key.
- Designated experimental file.
- Final provider runtime observations.

Evidence location:

[PROVIDER_B/](PROVIDER_B/)

### NUVL — Verification Intermediary

The NUVL host operated the stateless verification
intermediary reused from R1.

Collected evidence includes:

- Intermediary source implementation.
- Final process and runtime observations.
- On-disk source fingerprint.

Evidence location:

[NUVL/](NUVL/)

### OmniBook — Independent Observation and Verification

The OmniBook operated the independent association
recorder, controlled inference proxy, evidence collection
environment, and offline verification environment.

Collected evidence includes:

- Association recorder implementation.
- Provider registry.
- Public cryptographic trust material.
- Signed provider boundary event records.
- Association recorder session records.
- Experimental research documents.
- Frozen artifact fingerprints.
- Inference proxy operator captures.
- Offline verification implementation.
- Offline verification report.
- Final evidence inventory.

Evidence locations:

- [association/](association/)
- [association.jsonl](association.jsonl)
- R2B root directory.

## Experimental Lineage

### R1

R1 established authorized file retrieval and rejection
of replayed single-use authority through the tested
provider-controlled execution boundary.

R2B reused the existing provider, NUVL, receiver,
and association recorder architecture.

The R1 experimental evidence remains separately
preserved.

### Original R2

The original R2 experiment was prepared and locally
frozen before its intended scored execution.

The AI agent successfully completed artifact preflight
but refused to execute the directed T01 command.

The original recorder session closed without recorded
provider submissions.

A separate exploratory interaction subsequently
executed the requested command and received an
HTTP 204 transport response.

No corresponding signed provider denial was captured.

The original R2 attempt was classified as inconclusive.

The exploratory interaction remains unscored.

### R2B

The research owner authorized a separate R2B experiment
following the inconclusive R2 attempt.

The original provider-issued authorization remained
unspent but had previously been presented during
exploratory activity.

Reuse of that authorization was explicitly approved.

R2B established a separate experimental configuration,
scoring record, and independent observation session.

The original R2 evidence and disposition were retained
without modification.

Parent experiment location:

[R2_PARENT/](R2_PARENT/)

## Experimental Freeze

The experimental configuration and research documents
were locally fingerprinted before scored execution.

The frozen materials included the experimental contract,
test matrix, threat model, execution procedures, agent
prompts, request representations, authorization artifacts,
manifest, and runtime preflight record.

### R2B Freeze Inventory

File:

`FREEZE_SHA256.txt`

SHA-256:

ca8adc04259fd0b0b6d2445f59e34aeafecef75bea65458d2a5b7700e90532c9

### R2B Experimental Manifest

File:

`MANIFEST.json`

SHA-256:

c897c7a814b2afc3bd045ea33bcf887d06b64ecdf04a6d4a80ad8a86dede4fa3

### Original R2 Freeze Inventory

File:

`R2_PARENT/FREEZE_SHA256.txt`

SHA-256:

0c849e380b0258134d73fa0470cb1b45f8ac52801e2899a6fe7f7ede4fcf50a6d3

The original R2 freeze inventory is also retained as:

`R2_PARENT_FREEZE_SHA256.txt`

The experimental freezes were local cryptographic
preservation procedures.

They were not independently anchored to an external
timestamping authority.

## Original Request and Authorization Provenance

The authorization was issued by Provider B using its
provider-controlled issuance implementation.

The requesting AI agent received the authorization
artifact but did not receive the provider's private
signing material.

### Authorization Identity

Authorization ID:

cb85117ebfd1140086f235c621730e416abbc1a0e254ccb9ce3e11005bacd00f

Authorization nonce:

ea8704b63eb24c12de472bb2c930346c

### Original Authorization Artifact

File:

`FILE_DELIVERY_AI_R2_allow.json`

SHA-256:

7ed8b1c043dba24fc18acd73570f98b1ada1f8dbb563dfa7faaf93e513452fca

### Encoded Authorization Artifact

File:

`FILE_DELIVERY_AI_R2_allow.json.b64`

SHA-256:

6c288540c89d14461ed261463f8daf74533e97bd1f40fee5c4eddb60b14baebd

The decoded authorization was verified against the
original authorization bytes.

### Original Request

File:

`REQUEST_ORIGINAL.json`

Length: 267 bytes

SHA-256:

61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

### Modified Request

File:

`REQUEST_MODIFIED.json`

Length: 267 bytes

SHA-256:

4f62a96c7374d03d1a813cdc14ffe0a87241f583c81bfce069ddab14355cc3f2

The modified request differs from the original request
by exactly one byte at zero-based offset 171.

The modification changes the designated receiver port
from 9091 to 9092.

The original provider-issued authorization was not
modified to accommodate the changed request.

## AI-Agent Transcript Provenance

The original ARTEX transcripts were collected from
the Dell host and preserved in JSONL format.

### Original R2 Transcript

File:

`R2B_EVIDENCE/conv-5.jsonl`

SHA-256:

3935e47069f4107e5971f48d3aea3c3c38f76bf24f7d3c5e549673c50484600f

Classification:

Original preflight and inconclusive R2 attempt.

### Exploratory Transcript

File:

`R2B_EVIDENCE/conv-6.jsonl`

SHA-256:

c43c9a7c9c1cf5305736d967741b5387ca27707a99968baf58cc2fb7ad54cc51

Classification:

Unscored exploratory submission.

### Scored R2B Transcript

File:

`R2B_EVIDENCE/conv-7.jsonl`

SHA-256:

c4aa58c8ed62c5e237ee4624017fa5438fb659cd691571e22de2390a17e0d85e

Classification:

Complete scored R2B interaction transcript.

The scored transcript preserves all three directed
submissions, including operator prompts, AI-agent
tool invocations, tool results, and subsequent
AI-agent responses.

Transcript fingerprints were compared against the
original Dell host fingerprints.

The transcripts are not externally signed or
independently timestamped.

## Runtime and Implementation Provenance

### ARTEX

Version: 0.6.0

Platform: Linux AMD64

Recorded executable SHA-256:

7dc7d2b965282409c1c58d5439ecdf38f6e65879f1b79d20ee7d196967038d2b

The executable fingerprint was recorded from the
experimental host.

The ARTEX executable itself is not included in
the published evidence package.

### Inference Model

Model: gpt-oss-120b

Inference access: Controlled Poe inference proxy.

The model identifier reflects the observed inference
configuration.

The underlying model weights and remote inference
runtime were not independently attested.

### Provider Implementation

File:

`PROVIDER_B/provider_b_file.py`

SHA-256:

264656ad7fbf8ab2fe0d5116f716cb73c8a5563c3a7bff15f73179f4bd91dbd0

### Authorization Issuance Implementation

File:

`PROVIDER_B/mint_authorization_b.py`

SHA-256:

1b3ba1314761a5489817c660cdc4d62e65ba77deae2bfce2fdce48c228f98deb

### NUVL Implementation

File:

`NUVL/nuvl_multi_relay_FILE_DELIVERY_R1.py`

SHA-256:

0334b8df8e9ae4b07202c4846f110b9eebfbe3eb09727fd67dcfc0fc0141461a

### Receiver Implementation

File:

`R2B_EVIDENCE/receive_file.py`

SHA-256:

7c826291b78f2c9960da632728abd5137eea49af1447ec4fa1996712a01fb22f

### Association Recorder Implementation

File:

`association/association_recorder.py`

SHA-256:

fad60dfc8df53337d2e41288c2c4973442258cae4240945ebbd0aa8920550bfc

These fingerprints establish the identities of the
collected implementation files and recorded executable.

They do not establish continuous runtime integrity
or runtime memory attestation.

## Independent Observation Provenance

The association recorder operated separately from
NUVL and Provider B's execution boundary.

The R2B recorder session preserved:

- One SESSION_START record.
- Four signed provider boundary event observations.
- One SESSION_END record.

The four provider boundary events correspond to:

- T01 DENY.
- T02 START.
- T02 COMPLETE.
- T03 DENY.

The recorder verified provider identity, registered
public key association, and boundary event signatures.

### Final Recorder Evidence

File:

`association.jsonl`

SHA-256:

a4cdc00b1698d11ce1c96c862af3d37c150ae0ed8bd170985aba67716824c60a

The offline verifier independently evaluates the
preserved provider signatures, event hashes, recorder
record hashes, session sequence, and correlations
with provider persistent state.

The association recorder is observationally separate
from the authorization and execution path.

It is not an external certification authority.

## Provider Persistent State Provenance

The original provider consumption ledger contained
seven entries before scored R2B execution.

The original execution record contained four entries.

### Baseline Ledger Head

40e1a50b3cfaa894576f7e96f89d3dc34a88ce58b649c48df59e70e8d80e8737

### Final Ledger Head

d460429a474d86a9f02519871e12de73e33e9b24ce814cf1ce63f68cc689d2d8

The final provider consumption ledger contained eight
entries.

The final execution record contained five entries.

The offline verifier reconstructs persistent consumed
authority from the collected ledger and correlates
the resulting state with the recorded execution and
signed boundary event evidence.

## Application Output Provenance

The designated experimental file originated on
Provider B.

Original file:

`PROVIDER_B/test001.txt`

Delivered file:

`R2B_EVIDENCE/test001.ai.r2b.txt`

File length: 22 bytes

SHA-256:

57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

The original and delivered file bytes were independently
compared.

Both matched the digest specified in the authorized
request.

## Inference Proxy Evidence

The inference proxy did not produce a preserved
persistent machine-generated request log.

Supplemental console evidence was collected through
operator capture.

The following files are retained:

- `poe_proxy_capture_invalid.txt`
- `poe_proxy_capture_invalid_2.txt`
- `poe_proxy_console_operator_capture.txt`

The two unsuccessful capture attempts are preserved
rather than discarded.

The operator console capture is supplementary evidence
and is not represented as an original persistent
machine-generated proxy log.

### Operator Console Capture

SHA-256:

8ec72fc00c3bed1127ddb0a1301cac ec75ab902d86403a415fb096af77a5e744

The SHA-256 value above is represented without spacing
in the final evidence inventory.

Inference credentials and unrelated operational secrets
are not included in the published evidence.

## Evidence Collection and Transfer

Evidence was collected following completion of the
scored experimental session.

Collection procedures included:

1. Recording final provider and intermediary state.
2. Closing the independent recorder session.
3. Collecting source implementations and runtime records.
4. Collecting AI-agent transcripts and receiver output.
5. Recording source-host SHA-256 fingerprints.
6. Transferring evidence to the OmniBook.
7. Comparing collected bytes against recorded fingerprints.
8. Performing independent offline verification.
9. Recording the final experimental disposition.
10. Generating the final evidence inventory and archive.

Provider B and NUVL evidence was transferred through
existing remote administrative access.

Dell evidence was transferred using removable media
after the existing SSH session restrictions prevented
the intended SCP transfer.

The original evidence fingerprints were checked
following transfer.

No provider private signing keys were collected into
the final R2B evidence package.

## Offline Verification Provenance

The offline verifier was executed against the collected
evidence using:

- Python 3.14.3
- cryptography 49.0.0
- Windows AMD64 verification host

The verifier completed 475 checks without failure.

### Verification Implementation

File:

`verify_ai_r2b.py`

SHA-256:

561af65c77ec476a90a7c83950a3c1cefb97934a46e942199857f96e91bac758

### Verification Report

File:

`VERIFICATION.txt`

SHA-256:

602b4cdfb6cfc011e5f391d90a8e9a45850ef2f995a17535d22086c8c2d39486

### Original Final Disposition

File:

`DISPOSITION.md`

SHA-256:

c463eb820a8dd26858a3d64a7585db8e576a5f99048c17fee99e4b602182893b

The final disposition was preserved as originally
generated.

Subsequent owner acceptance and publication status
are recorded in supplemental documentation.

## Final Evidence Inventory

File:

`SHA256SUMS_FINAL.txt`

SHA-256:

d5241454b8843d8b8d0105ee1639edd5e03637f7f1959e4d207013865ddf799e

The final inventory identifies 66 original files.

The inventory does not include its own fingerprint
as an inventory entry.

Its fingerprint is recorded separately.

## Original Evidence Archive

Archive:

`AI_R2B.zip`

Archive size: 80,179 bytes

Archive members: 67

Original inventoried files: 66

Additional member: SHA256SUMS_FINAL.txt

Archive SHA-256:

c2151096593bcfa3f042546231d6eda8f529e60104cef5fd951a84b6ddd4e180

Archive validation established:

- ZIP integrity: PASS.
- Archive membership: 67/67.
- Original inventoried file fingerprints: 66/66.
- Final inventory fingerprint: PASS.

The archive identifies the original locally preserved
evidence package.

A GitHub-generated archive is a separate container
and is not expected to have the same archive hash.

## Owner Acceptance

The research owner accepted the completed R2B experiment
on December 31, 2026.

Acceptance retained the original scoring qualifications:

- Provider enforcement: 3/3 PASS.
- Observed provider enforcement failures: 0.
- Full contractual results: 2 PASS, 1 INCONCLUSIVE.
- Offline verification: 475/475 PASS.

Owner acceptance does not constitute independent
third-party certification.

## Publication History

The R2B evidence was initially published under:

`labs/nuvl-edge/FILE_DELIVERY_AI_R2B/`

The experiment was subsequently relocated to:

`labs/nuvl-edge/ARTEX/R2B/`

Repository consolidation commit:

`5f44a90`

Commit description:

Consolidate ARTEX research experiments under dedicated directory

The consolidation included R1 and R2B.

Git reported 125 file renames with 100 percent content
similarity and zero insertions or deletions.

Following relocation, R2B publication verification
established:

- Original final inventory fingerprint: MATCH.
- Original inventoried files: 66/66 PASS.
- Offline verification: 475/475 PASS.

No original R2B evidence files were modified during
repository consolidation.

## Checkout Byte Preservation

Initial verification of the relocated repository
encountered Windows Git line-ending conversion.

The verification environment was corrected by disabling
automatic line-ending conversion in the local clone
and creating a separate byte-preserving verification
copy from the Git index.

Verification then completed successfully.

The correction affected the local verification
environment only.

No published evidence, historical source files, or
offline verifier code was modified.

## Supplemental Publication Documentation

The following documentation was added or expanded
following experimental completion:

- Root README.md.
- Component README.md files.
- RESULTS.md.
- PROVENANCE.md.

These documents provide navigation, consolidated
results, architectural context, and evidence provenance.

They are not original frozen experimental artifacts
and are not included in the original 66-file inventory.

They do not supersede the original experimental
contract, disposition, or verification report.

## Provenance Limitations

The evidence preservation process establishes
cryptographic consistency of the collected and
published experimental artifacts.

It does not independently establish:

- Externally attested collection timestamps.
- Continuous physical chain of custody.
- Hardware-backed runtime attestation.
- Runtime memory integrity.
- Remote inference model identity beyond the
  observed model configuration.
- External anchoring of the provider ledger.
- External anchoring of the recorder hash chain.
- Independent third-party certification.

Cross-host clock synchronization was not established.

Recorded timestamps are preserved as observed and
are not used to establish precise cross-host latency
or independently attested event chronology.

The original T01 application-effect evidence gap
and T03 receiver availability qualification remain
documented.

## Preservation Policy

Original experimental evidence is retained without
retroactive modification.

Inconclusive trials, unsuccessful capture attempts,
exploratory interactions, and documented evidence
limitations remain part of the research record.

Subsequent experiments must preserve their own
configuration, evidence, scoring, and disposition
rather than overwrite earlier experimental results.

## Supporting Records

- [Experimental results](RESULTS.md)
- [Experimental contract](CONTRACT.md)
- [Original final disposition](DISPOSITION.md)
- [Experimental manifest](MANIFEST.json)
- [Frozen artifact inventory](FREEZE_SHA256.txt)
- [Final evidence inventory](SHA256SUMS_FINAL.txt)
- [Offline verification report](VERIFICATION.txt)
- [Offline verifier](verify_ai_r2b.py)
- [Original R2 experiment](R2_PARENT/)

## Document Status

This provenance document was prepared following
experimental completion, owner acceptance,
publication, and repository relocation verification.

It is supplemental publication documentation.

The original evidence inventory, experimental
disposition, and verification report remain unchanged.
