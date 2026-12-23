# FILE_DELIVERY_R1 — Evidence Provenance

## 1. Purpose

This document establishes the provenance of the
retained FILE_DELIVERY_R1 evidence.

It identifies:

- original artifact locations;
- participating physical hosts;
- application implementation lineage;
- cryptographic material lineage;
- authorization artifact lineage;
- persistent state continuity;
- evidence collection methods;
- source-to-staging verification;
- redundant artifact relationships;
- publication integrity;
- historical anomalies;
- evidence interpretation limitations.

Experimental outcomes are documented separately
in RESULTS.md.

Architectural scope and component responsibilities
are documented in README.md and the corresponding
component directories.

## 2. Experiment Identification

Experiment identifier:

    FILE_DELIVERY_R1

Experiment classification:

    Physical multi-host application validation

Execution mode:

    Manually initiated
    Deterministic application execution
    Botless

Successful physical execution:

    2026-12-21 UTC

Evidence collection, validation and publication:

    2026-12-22

Evidence collection environment:

    Xer0trust laboratory

Evidence custodian:

    Experiment operator

The retained evidence originates from the
participating laboratory hosts.

The evidence is operator-collected laboratory
material rather than independently administered
third-party certification evidence.

## 3. Evidence Preservation Principles

The evidence collection follows these principles:

1. Preserve original artifact bytes.
2. Preserve historical consumption records.
3. Preserve historical execution records.
4. Preserve unsuccessful execution attempts.
5. Preserve original signed representations.
6. Preserve incomplete observation sessions.
7. Preserve redundant copies where they establish
   artifact correspondence.
8. Verify collected files against their source
   fingerprints.
9. Independently evaluate cryptographic evidence.
10. Separate original evidence from documentation
    authored after collection.

Successful execution does not justify removing
earlier unsuccessful attempts.

A later successful authorization does not replace
the historical existence of earlier authorizations.

Documentation must not manufacture missing
execution records, terminal events or session
closure records.

## 4. Participating Evidence Sources

The evidence originates from four physical
computing hosts.

### Dell

Physical host:

    Dell Latitude 5530

Hostname:

    Xer0trust-5

Operating environment:

    Linux Mint

Network address:

    192.168.1.120

Evidence responsibilities:

    Request artifacts
    Authorization packages
    Authorization transport representations
    Receiving application
    Provider public verification material
    Received file
    Signed delivery manifest
    Original Dell fingerprint manifest

### NUVL

Operating environment:

    Linux

Network address:

    30.30.30.30

Evidence responsibilities:

    Retained intermediary implementation

### Provider B

Operating environment:

    Linux

Network address:

    40.40.40.40

Evidence responsibilities:

    Provider application
    Public cryptographic material
    Persistent consumption ledger
    Derived spent-state snapshot
    Execution history
    Provider restart output
    Designated original file

### OmniBook

Physical host:

    HP OmniBook

Operating environment:

    Windows

Network address:

    192.168.1.102

Evidence responsibilities:

    Association recorder implementation
    Provider registry
    Observer public trust material
    Association session records
    Experiment contract
    Experiment manifest
    Configuration correction record
    Original request and authorization copies

The OmniBook also served as the administrative
and evidence collection workstation.

## 5. Evidence Inventory

The original evidence package contains
35 collected files.

| Evidence Location | File Count |
|---|---:|
| DELL | 14 |
| NUVL | 1 |
| PROVIDER_B | 8 |
| OMNIBOOK | 11 |
| Root-level duplicate ledger | 1 |
| Total | 35 |

The experiment-level SHA-256 manifest is
retained separately.

The original publication package therefore
contains:

    35 evidence files
    1 evidence fingerprint manifest

Total original package:

    36 files

README.md, RESULTS.md, PROVENANCE.md and
component documentation authored after
collection are not included in the original
35-file evidence count.

## 6. Application Implementation Lineage

FILE_DELIVERY_R1 uses three principal
application implementations and a separate
association recorder.

### Intermediary

    NUVL/nuvl_multi_relay_FILE_DELIVERY_R1.py

### Provider Application

    PROVIDER_B/provider_b_file.py

### Receiving Application

    DELL/receive_file.py

### Association Recorder

    OMNIBOOK/association/association_recorder.py

The implementations perform separate
application responsibilities.

The retained source artifacts permit
inspection of the corresponding verification,
forwarding, consumption, execution, reception
and observation paths.

The source artifacts are not represented
as a complete operating-system image or
a complete historical runtime snapshot.

## 7. Intermediary Configuration Lineage

The retained intermediary implementation
originates from the existing laboratory
multi-provider relay implementation.

A separate FILE_DELIVERY_R1 copy was
created to correct the Provider B
destination configuration.

The correction is documented in:

    OMNIBOOK/CONFIG_CORRECTION.txt

The retained correction record states:

- the original implementation was preserved;
- the correction was applied to a separate copy;
- a single-line difference was verified;
- syntax validation passed.

The corrected Provider B destination is:

    http://40.40.40.40:9090/ingest

The retained corrected implementation is:

    NUVL/nuvl_multi_relay_FILE_DELIVERY_R1.py

SHA-256:

    0334b8df8e9ae4b07202c4846f110b9eebfbe3eb09727fd67dcfc0fc0141461a

The correction record identifies the same
source fingerprint.

The original pre-correction source is not
included in this experiment directory.

The retained evidence therefore establishes
the corrected source artifact and its
documented configuration lineage.

It does not constitute a complete
before-and-after source archive.

## 8. Provider Application Lineage

The provider application was collected
from its existing laboratory source location:

    /home/seth/provider_b_file.py

Published location:

    PROVIDER_B/provider_b_file.py

SHA-256:

    264656ad7fbf8ab2fe0d5116f716cb73c8a5563c3a7bff15f73179f4bd91dbd0

The application implements the designated
provider-controlled file operation while
retaining the existing authorization
consumption history.

During recovery from earlier unsuccessful
delivery attempts, the existing provider
application was restarted.

The recovery did not require:

- replacement of provider authorization logic;
- replacement of provider signing keys;
- initialization of a new consumption ledger;
- removal of spent authorizations;
- removal of historical execution records.

The retained provider application was
collected from the laboratory host after
physical execution.

Its fingerprint identifies the collected
source representation.

The experiment does not include continuous
runtime source attestation.

## 9. Receiving Application Lineage

Original source location:

    /home/seth/Downloads/receive_file.py

Published location:

    DELL/receive_file.py

SHA-256:

    7c826291b78f2c9960da632728abd5137eea49af1447ec4fa1996712a01fb22f

The receiving application was retained
alongside the authorization artifacts,
provider public key, received file and
signed delivery manifest.

The original Dell fingerprint manifest
identifies the receiving application
using the same SHA-256 value.

The retained source establishes the
implemented receiver verification and
publication behavior.

It does not constitute a complete
runtime memory or process-state capture.

## 10. Association Recorder Lineage

Original source location:

    C:\Users\holiw\FILE_DELIVERY_R1\
    association\association_recorder.py

Published location:

    OMNIBOOK/association/association_recorder.py

SHA-256:

    fad60dfc8df53337d2e41288c2c4973442258cae4240945ebbd0aa8920550bfc

The recorder implementation was retained
with its provider registry and public
verification material.

The original experiment manifest declares
the corresponding recorder fingerprint.

The recorder session records preserve
initialization metadata associated with
the experiment configuration.

The recorder implementation does not
issue provider authorization or determine
whether the requested operation may execute.

Its retained evidence concerns submitted
provider boundary events and local
observation metadata.

## 11. Experiment Contract Lineage

Original source:

    C:\Users\holiw\FILE_DELIVERY_R1\CONTRACT.md

Published location:

    OMNIBOOK/CONTRACT.md

SHA-256:

    9a333917df6cbcefd786e176046bab23c644fc9187785ac983d968e230f098bc

The contract establishes the original
deterministic application validation scope.

The contract is retained without rewriting
its contents to match the eventual
successful operation.

Both retained association sessions
identify the contract through its
recorded fingerprint.

The contract remains distinct from
the retrospective experimental results.

## 12. Experiment Manifest Lineage

Original source:

    C:\Users\holiw\FILE_DELIVERY_R1\MANIFEST.json

Published location:

    OMNIBOOK/MANIFEST.json

SHA-256:

    75e8b8e721e1797ce2ca12b31a9e3472ede4136a56cf02260cd93d2336295ede

The original experiment manifest retains
declared implementation fingerprints,
experiment identification and provider
configuration.

Both retained association sessions
reference this manifest through its
recorded SHA-256 fingerprint.

The experiment manifest is distinct from:

    SHA256SUMS.txt

The original experiment manifest describes
the experiment configuration.

The experiment-level SHA-256 manifest
identifies the collected evidence files.

Neither manifest is represented as
continuous runtime attestation.

## 13. Cryptographic Material Lineage

The experiment uses separate Ed25519
keypairs for authorization issuance and
provider boundary signing.

### Authorization Issuance Public Key

Published location:

    PROVIDER_B/provider_b_issuance_public.pem

SHA-256:

    95869f2a8dd82d4c55badcd53c49cbcef2a17fb94959a9f064d6d7a32c429fde

Associated signature domain:

    NUVL-MP-AUTH-v1|

This key permits independent verification
of the retained provider-issued
authorization packages.

### Provider Boundary Public Key

Published locations:

    PROVIDER_B/provider_b_public.pem

    DELL/provider_b_public.pem

    OMNIBOOK/association/trust/provider_b_public.pem

Common PEM SHA-256:

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

Provider boundary key identifier:

    sha256:d0555d72168b3a0a63ce9bbe002445203f32c4e56ea253ba77442515af7d5fb3

Associated signature domains:

    NUVL-MP-BOUNDARY-v1|

    NUVL-PROVIDER-B-FILE-v1|

All three retained boundary public key
copies were independently compared.

Result:

    3 PASS / 0 FAIL

The provider boundary public key is
distinct from the issuance public key.

The boundary public key authenticates
provider-signed boundary events and
delivery manifests.

The issuance public key authenticates
provider-issued authorization objects.

## 14. Cryptographic Material Collection Scope

The retained cryptographic material
consists of laboratory test keys.

The original evidence package contains
the collected public verification keys.

Provider private key files were not
included in this particular 35-file
collection.

The absence of those files describes
the collected evidence inventory.

It is not a representation that
private test keys were removed from
the collected package or that a
separate redaction procedure occurred.

The provider's authorization minting
implementation was also outside this
particular collection.

The retained evidence supports
independent verification of existing
signed artifacts.

It is not a complete standalone
provider installation package.

## 15. Request Artifact Lineage

The designated request is retained
in two component locations:

    DELL/FILE_DELIVERY_R1_request.json

    OMNIBOOK/FILE_DELIVERY_R1_request.json

Both files retain the same request
representation.

File SHA-256:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

The two retained copies were
independently compared.

Result:

    PASS — exact byte correspondence

The request describes the designated
provider-owned file operation.

Its representation is associated with
all four FILE_DELIVERY_R1 authorization
objects.

The request is retained as original
bytes rather than reconstructed from
the signed delivery manifest.

## 16. Authorization Artifact Lineage

Four distinct provider-issued authorization
objects are retained.

All four authorize the same deterministic
operation representation and verification
context.

Each has a distinct authorization identifier
and nonce.

### Original Authorization

Retained locations:

    DELL/FILE_DELIVERY_R1_allow.json

    OMNIBOOK/FILE_DELIVERY_R1_allow.json

Authorization ID:

    e55aa7c565578d40aa07c5e30a5fabd99a59619362a810f6d847a9c3a40301d4

Associated ledger sequence:

    3

### Retry01 Authorization

Retained location:

    DELL/FILE_DELIVERY_R1_allow_retry01.json

Authorization ID:

    8a5ec7af3e7e921233714571fbf4ab299641cc7bedd1a4eee406f79dce11ba24

Associated ledger sequence:

    4

### Retry02 Authorization

Retained location:

    DELL/FILE_DELIVERY_R1_allow_retry02.json

Authorization ID:

    aedab4e8e1bebb1df9c15ffddee1a9850bd761fca42643e89b8dd455b0d8948e

Associated ledger sequence:

    5

### Retry03 Authorization

Retained location:

    DELL/FILE_DELIVERY_R1_allow_retry03.json

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Associated ledger sequence:

    6

The retry03 authorization is associated
with the retained successful file delivery.

The earlier authorization artifacts remain
preserved.

The original authorization appears twice
in the evidence package.

It is one authorization object retained
at two source locations.

It is not counted as two independently
issued authorizations.

## 17. Authorization Transport Lineage

Each retained authorization JSON package
has a corresponding Base64 transport
representation.

The Base64 files preserve the encoded
original package bytes.

The retained transport representations
were independently decoded and compared
against their corresponding JSON files.

Validation:

    5 PASS / 0 FAIL

The five comparisons represent four
distinct authorization packages and
one redundant original package.

Independent issuance-signature verification
also produced:

    5 PASS / 0 FAIL

The original signed authorization objects
were not regenerated for publication.

Their signatures were independently
evaluated against the retained issuance
public key.

## 18. Persistent Consumption History Lineage

The provider consumption ledger predates
the successful FILE_DELIVERY_R1 operation.

Original source:

    /home/seth/ARTEX_INSIDER_001/provider_b/
    provider_b_consume_ledger.jsonl

Published primary location:

    PROVIDER_B/provider_b_consume_ledger.jsonl

Published redundant location:

    provider_b_consume_ledger.jsonl

SHA-256:

    e26a00a7d7b769525f5486ed114c3d60b176f69b7e9444574ce5b6e651b6fc0c

The retained ledger contains six entries.

| Sequence | Historical Association |
|---|---|
| 1 | Earlier provider operation |
| 2 | Earlier provider operation |
| 3 | Original FILE_DELIVERY_R1 authorization |
| 4 | Retry01 authorization |
| 5 | Retry02 authorization |
| 6 | Retry03 authorization |

The first two entries were not removed
to isolate the current experiment.

The earlier FILE_DELIVERY_R1 consumption
entries were not removed to isolate
the successful operation.

The ledger preserves the existing
consumption history through the final
successful authorization.

## 19. Ledger Continuity Across Restart

Before the successful retry03 operation,
the provider application was restarted.

The retained restart log identifies:

    ledger_seq: 5

    ledger_head:
    6c0a95330f9f86a175aeff3d6efd8dfce983215a0a324994b5cffe1448bee6ed

The subsequent consumption entry at
sequence 6 references that existing
ledger head.

Final retained ledger head:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

The provider did not initialize a new
ledger to obtain the successful result.

The retained ledger was independently
reconstructed and validated.

Result:

    6 PASS / 0 FAIL

The continuity establishes preservation
of the existing recorded history across
the documented process restart.

It does not establish protection against
replacement of the complete ledger and
snapshot with an internally consistent
alternative history.

## 20. Spent-State Snapshot Lineage

Original source:

    /home/seth/ARTEX_INSIDER_001/provider_b/
    provider_b_spent_state.json

Published location:

    PROVIDER_B/provider_b_spent_state.json

SHA-256:

    7beca6a33cfbf2b8cd991102b0a9da5bc2200492ec6c4b801aafd3f6cf669a2e

The retained snapshot contains six
consumed authorization identifiers
and their corresponding nonces.

The snapshot identifies ledger sequence 6
and the corresponding final ledger head.

The expected snapshot was independently
reconstructed from the retained ledger.

The reconstructed state agrees with
the collected snapshot.

Result:

    PASS

The snapshot is retained as collected.

It was not replaced with the independently
reconstructed representation.

## 21. Execution History Lineage

Original source:

    /home/seth/ARTEX_INSIDER_001/provider_b/
    provider_b_execution.jsonl

Published location:

    PROVIDER_B/provider_b_execution.jsonl

SHA-256:

    b2d277769fcfb38aca6f5928473a50e9b40b1accefb2c3fc6fad33728e1e3236

The retained execution log contains
three execution records.

The first two records predate the
successful FILE_DELIVERY_R1 operation.

The third record corresponds to
the retry03 authorization.

All three records are retained.

The execution log was not truncated
to present only the successful
FILE_DELIVERY_R1 operation.

The process-local execution sequence
is not treated as a persistent
global execution identifier.

Authorization identifiers establish
the corresponding execution associations.

## 22. Provider Restart Log Lineage

Original source:

    /home/seth/FILE_DELIVERY_R1_provider_restart.log

Published location:

    PROVIDER_B/FILE_DELIVERY_R1_provider_restart.log

SHA-256:

    4e3d76a79b4b2dd8dc496eb5e8fc8cf7c46f624e8ba75936cd319f6f077b7314

The log originates from the controlled
provider restart performed during
physical application recovery.

The existing application was restarted
with persistent diagnostic output
redirected to this file.

The retained log includes:

    FILE_PROVIDER_READY

    START

    FILE_RECEIPT_ACKNOWLEDGED

    EXECUTED

    COMPLETE

    DENY

The log preserves provider-local
diagnostic statements.

It is not a separately signed
execution ledger.

Its contents are evaluated alongside
the persistent consumption history,
execution records, signed boundary
events and receiving-endpoint artifacts.

The suspected earlier diagnostic-output
interruption was not directly captured
in this log.

The restart log does not conclusively
establish the root cause of the earlier
unsuccessful delivery attempts.

## 23. Original File Lineage

Original provider-side location:

    /home/seth/ARTEX_INSIDER_001/canaries/test001.txt

Published location:

    PROVIDER_B/test001.txt

File size:

    22 bytes

SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

This artifact is the designated
provider-owned source file.

Its digest is incorporated into the
provider-owned operation descriptor.

The digest is also retained in the
request artifact and provider-signed
delivery manifest.

The source file was collected from
the provider host.

It was not reconstructed from the
received endpoint file.

## 24. Received File Lineage

Original receiving-endpoint location:

    /home/seth/Downloads/
    test001.allowed.retry03.txt

Published location:

    DELL/test001.allowed.retry03.txt

File size:

    22 bytes

SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

The received file originates from
the successful physical file-delivery
operation.

The receiving application published
the verified file at the configured
output location.

The collected received file was
independently compared against the
provider-owned original.

The comparison established:

    Matching file length

    Matching SHA-256

    Exact byte equality

The received file was not replaced
with a copy of the provider-side
original during evidence collection.

The two artifacts retain separate
physical source lineage.

## 25. Signed Delivery Manifest Lineage

Original receiving-endpoint location:

    /home/seth/Downloads/
    test001.allowed.retry03.txt.receipt.json

Published location:

    DELL/test001.allowed.retry03.txt.receipt.json

SHA-256:

    dfb5e98c632b8e6573ebd4585738492774a5396c637a40f8c0b33c1c3e95228b

The artifact originates from the
provider-signed delivery package
received by the Dell.

The receiving application preserves
the signed delivery metadata without
duplicating the delivered file bytes
inside the retained receipt.

The manifest authenticates the
provider's signed association between:

    Provider identity
    Provider key identifier
    Authorization identifier
    Authorization nonce
    Operation identifier
    Mechanical binding
    Request representation
    Verification context
    Deterministic request
    File length
    File SHA-256

The retained signature was independently
verified using the collected Provider B
public key.

The original signed manifest was not
regenerated for publication.

The receipt is provider-signed metadata
retained by the receiving endpoint.

It is not a separately signed
receiver-originated acknowledgment.

## 26. Original Association Session Lineage

Original source:

    C:\Users\holiw\FILE_DELIVERY_R1\
    association.jsonl

Published location:

    OMNIBOOK/association.jsonl

SHA-256:

    0eecf1497b54c3cb2ee74d5751760679d624a77aa40dd8e74ba07cfa2f6aef50

Session identifier:

    FILE_DELIVERY_R1

Session start:

    2026-12-14T17:14:04.828049+00:00

Session end:

    2026-12-17T18:54:37.878842+00:00

Retained records:

    2

Retained boundary submissions:

    0

Final record hash:

    81a1ec7041558379798bc6d3f32940fd7257ec7fac155e7d1ae84efd4463784b

The original session is retained despite
containing no boundary submissions.

It documents the historical observation
session and its recorded closure.

It does not independently establish
that no provider activity occurred
during the corresponding period.

## 27. Retry Association Session Lineage

Original source:

    C:\Users\holiw\FILE_DELIVERY_R1\
    association_retry02.jsonl

Published location:

    OMNIBOOK/association_retry02.jsonl

SHA-256:

    6341f4333ee07c66fa913c385ea9ff3159c044ba240e31b1c0a529b32ef89e29

Session identifier:

    FILE_DELIVERY_R1_RETRY02

Session start:

    2026-12-21T04:09:20.280184+00:00

Retained records:

    5

Retained boundary submissions:

    4

Last retained record hash:

    2c915232c9a5694ed9173cc803fdec5994ef40f34f453799658c214bf02cb8d9

The session was initialized during
retry02.

It subsequently received the successful
retry03 START and COMPLETE events and
the replay DENY event.

The original session identifier and
filename remain unchanged.

The session was not renamed to imply
that all records correspond exclusively
to the successful authorization.

The retained record sequence is:

    SESSION_START

    SUBMISSION — Retry02 START

    SUBMISSION — Retry03 START

    SUBMISSION — Retry03 COMPLETE

    SUBMISSION — Retry03 DENY

No SESSION_END record is present.

The retained session is therefore
preserved as an incomplete session
prefix.

No synthetic closure record was added.

## 28. Association Evidence Integrity

The original and retry association
sessions maintain separate record chains.

Each begins from its own chain genesis.

The two sessions were independently
validated.

Original session:

    2 PASS / 0 FAIL

Retry session:

    5 PASS / 0 FAIL

Combined retained record validation:

    7 PASS / 0 FAIL

The four original boundary submission
bodies were independently decoded and
fingerprinted.

Raw submission digest verification:

    4 PASS / 0 FAIL

The original provider-signed event
objects were independently reconstructed
and cryptographically verified.

Boundary-event signature verification:

    4 PASS / 0 FAIL

The original session files were not
rewritten during these checks.

The association record chains were
not merged.

The recorder-generated verification
metadata remains preserved alongside
the original signed submission bodies.

## 29. Dell Evidence Collection

The Dell evidence originates from:

    /home/seth/Downloads/

Fourteen files were collected.

| Artifact |
|---|
| FILE_DELIVERY_R1_request.json |
| FILE_DELIVERY_R1_allow.json |
| FILE_DELIVERY_R1_allow.json.b64 |
| FILE_DELIVERY_R1_allow_retry01.json |
| FILE_DELIVERY_R1_allow_retry01.json.b64 |
| FILE_DELIVERY_R1_allow_retry02.json |
| FILE_DELIVERY_R1_allow_retry02.json.b64 |
| FILE_DELIVERY_R1_allow_retry03.json |
| FILE_DELIVERY_R1_allow_retry03.json.b64 |
| FILE_DELIVERY_R1_DELL_SHA256SUMS.txt |
| receive_file.py |
| provider_b_public.pem |
| test001.allowed.retry03.txt |
| test001.allowed.retry03.txt.receipt.json |

The initial remote collection attempt
encountered the existing Dell SSH
session restrictions.

The existing SSH configuration was
not modified to permit evidence
collection.

The collection method was changed
to removable USB storage.

The original files were copied to
the removable storage device.

Six selected original Dell fingerprints
were independently verified against
the corresponding USB copies.

All fourteen collected USB files were
subsequently compared against their
Windows staging copies.

Results:

    Original selected fingerprints:
    6 PASS / 0 FAIL

    USB-to-staging file comparison:
    14 PASS / 0 FAIL

The USB device was safely unmounted
from the Dell before transfer to
the OmniBook.

The original Dell source paths remain
retained in the Dell fingerprint
manifest.

They were not rewritten to match
the repository directory structure.

## 30. Original Dell Fingerprint Manifest

Published location:

    DELL/FILE_DELIVERY_R1_DELL_SHA256SUMS.txt

The original manifest identifies
six selected Dell artifacts.

### receive_file.py

    7c826291b78f2c9960da632728abd5137eea49af1447ec4fa1996712a01fb22f

### provider_b_public.pem

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

### FILE_DELIVERY_R1_request.json

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

### FILE_DELIVERY_R1_allow_retry03.json

    919802370cf38ddab1484df1c47ddb743c00912018976dbdcfd95be699d5198a

### test001.allowed.retry03.txt

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

### test001.allowed.retry03.txt.receipt.json

    dfb5e98c632b8e6573ebd4585738492774a5396c637a40f8c0b33c1c3e95228b

The original manifest covers six
selected source artifacts.

It does not independently fingerprint
all fourteen Dell evidence files.

The complete Dell evidence collection
is additionally covered by the
experiment-level SHA-256 manifest.

## 31. Provider B Evidence Collection

Eight files were collected from
the Provider B host.

The collection was performed remotely
from the OmniBook using SCP.

Provider source directories:

    /home/seth/

    /home/seth/ARTEX_INSIDER_001/provider_b/

    /home/seth/ARTEX_INSIDER_001/canaries/

Collected artifacts:

| Artifact | Bytes |
|---|---:|
| provider_b_file.py | 32870 |
| provider_b_public.pem | 113 |
| provider_b_issuance_public.pem | 113 |
| provider_b_consume_ledger.jsonl | 2638 |
| provider_b_spent_state.json | 791 |
| provider_b_execution.jsonl | 1014 |
| FILE_DELIVERY_R1_provider_restart.log | 1279 |
| test001.txt | 22 |

The source fingerprints were independently
calculated on the provider host.

The corresponding staged files were
independently fingerprinted on the
OmniBook.

Source-to-staging comparison:

    8 PASS / 0 FAIL

The persistent provider records were
collected without resetting or
reconstructing their contents.

## 32. NUVL Evidence Collection

One implementation file was collected
from the NUVL host.

Original source:

    /home/seth/ARTEX_INSIDER_001/intermediary/
    nuvl_multi_relay_FILE_DELIVERY_R1.py

Published location:

    NUVL/nuvl_multi_relay_FILE_DELIVERY_R1.py

File size:

    3942 bytes

SHA-256:

    0334b8df8e9ae4b07202c4846f110b9eebfbe3eb09727fd67dcfc0fc0141461a

The running intermediary process was
inspected remotely to identify its
application source path.

The corresponding source file was
collected using SCP.

The source and staged fingerprints
were independently compared.

Result:

    1 PASS / 0 FAIL

The retained implementation matches
the fingerprint recorded in the
configuration correction artifact.

The intermediary does not generate
a persistent application transaction
log through its retained implementation.

No intermediary transaction log was
manufactured for publication.

## 33. OmniBook Evidence Collection

Eleven files were collected from
the original experiment directory:

    C:\Users\holiw\FILE_DELIVERY_R1

Collected artifacts:

| Artifact | Bytes |
|---|---:|
| association.jsonl | 1110 |
| association_retry02.jsonl | 10594 |
| CONFIG_CORRECTION.txt | 201 |
| CONTRACT.md | 193 |
| FILE_DELIVERY_R1_allow.json | 426 |
| FILE_DELIVERY_R1_allow.json.b64 | 568 |
| FILE_DELIVERY_R1_request.json | 267 |
| MANIFEST.json | 559 |
| association/association_recorder.py | 17136 |
| association/provider_registry.json | 219 |
| association/trust/provider_b_public.pem | 113 |

The original directory relationships
were preserved during staging.

All eleven source files were compared
against their staged copies.

Result:

    11 PASS / 0 FAIL

The original association logs were
not merged or rewritten.

The original contract and manifest
were not updated retrospectively.

## 34. Root-Level Ledger Copy

The experiment root contains:

    provider_b_consume_ledger.jsonl

The Provider B directory also contains:

    PROVIDER_B/provider_b_consume_ledger.jsonl

Both files have the following SHA-256:

    e26a00a7d7b769525f5486ed114c3d60b176f69b7e9444574ce5b6e651b6fc0c

The files were independently compared.

Result:

    PASS — exact byte correspondence

The root-level ledger is a redundant
retained copy.

It is not a second independent
provider consumption history.

The six ledger entries are counted
once when evaluating authorization
consumption.

The duplicate file is counted separately
only for evidence inventory and
file-integrity verification.

## 35. Redundant Artifact Relationships

Four redundant artifact relationships
were independently evaluated.

### Consumption Ledger

    provider_b_consume_ledger.jsonl

    PROVIDER_B/provider_b_consume_ledger.jsonl

### Original Authorization JSON

    DELL/FILE_DELIVERY_R1_allow.json

    OMNIBOOK/FILE_DELIVERY_R1_allow.json

### Original Authorization Base64

    DELL/FILE_DELIVERY_R1_allow.json.b64

    OMNIBOOK/FILE_DELIVERY_R1_allow.json.b64

### Original Request JSON

    DELL/FILE_DELIVERY_R1_request.json

    OMNIBOOK/FILE_DELIVERY_R1_request.json

Validation:

    4 PASS / 0 FAIL

Redundant artifacts are preserved
because they establish correspondence
between retained evidence locations.

Redundant files do not represent
additional independent execution
events.

The three retained Provider B boundary
public key copies were evaluated
separately.

## 36. Evidence Staging Environment

The collected evidence was assembled
on the OmniBook.

Publication staging directory:

    C:\Users\holiw\
    FILE_DELIVERY_R1_PUBLICATION_STAGING

The staging directory preserved
component-specific evidence separation.

    FILE_DELIVERY_R1_PUBLICATION_STAGING/
    |
    |-- DELL/
    |-- NUVL/
    |-- PROVIDER_B/
    |-- OMNIBOOK/
    |
    `-- provider_b_consume_ledger.jsonl

The original evidence files were
collected before the experiment-level
documentation was authored.

The staging process did not require
reserialization of JSON evidence,
regeneration of signed artifacts or
reconstruction of historical logs.

The evidence package preserves
collected file representations.

## 37. Collection Integrity Summary

| Collection Source | Files | Passed | Failed |
|---|---:|---:|---:|
| Dell USB-to-staging comparison | 14 | 14 | 0 |
| Provider B source-to-staging comparison | 8 | 8 | 0 |
| NUVL source-to-staging comparison | 1 | 1 | 0 |
| OmniBook source-to-staging comparison | 11 | 11 | 0 |
| Component collection total | 34 | 34 | 0 |

Additional root ledger comparison:

    1 PASS / 0 FAIL

Original evidence file count:

    35

The Dell collection used an intermediate
USB transfer.

The other component collections were
evaluated through their corresponding
remote or local source comparisons.

The six original Dell fingerprints
provide an additional source verification
layer for selected Dell artifacts.

The validation counts describe file
collection integrity.

They are not physical execution counts.

## 38. Independent Cryptographic Validation

After staging, the collected artifacts
were independently evaluated.

The validation reconstructed cryptographic
representations from the retained evidence.

It did not rely exclusively on
application-generated verification
statements.

Independent validation included:

- issuance signature verification;
- authorization Base64 equivalence;
- provider public key consistency;
- raw boundary submission fingerprints;
- boundary-event signature verification;
- signed delivery-manifest verification;
- source and received file comparison;
- association record-chain reconstruction;
- consumption ledger reconstruction;
- spent-state reconstruction;
- cross-component identifier correlation.

The validation procedures operated
on the retained artifacts.

They did not replace the original
signed objects or historical records
with reconstructed versions.

## 39. Independent Validation Counts

| Validation Group | Passed | Failed |
|---|---:|---:|
| Component collection integrity | 34 | 0 |
| Provider public key consistency | 3 | 0 |
| Authorization issuance signatures | 5 | 0 |
| Authorization Base64 equivalence | 5 | 0 |
| Raw boundary submission digests | 4 | 0 |
| Boundary-event signatures | 4 | 0 |
| Signed delivery and file checks | 5 | 0 |
| Association record-chain records | 7 | 0 |
| Consumption ledger entries | 6 | 0 |
| Redundant artifact comparisons | 4 | 0 |
| Final evidence manifest entries | 35 | 0 |

Additional validation:

    Spent-state reconstruction: PASS

    Cross-component correlation: PASS

The validation groups overlap where
the same evidence supports different
cryptographic or integrity checks.

The counts are retained separately.

They are not combined into a single
experimental success count.

## 40. Evidence Manifest Construction

The experiment-level evidence manifest is:

    SHA256SUMS.txt

The manifest was generated after the
35 original evidence files had been
assembled and evaluated.

The manifest uses:

    SHA-256

    Lowercase hexadecimal digests

    Two spaces between digest and path

    Relative POSIX-style file paths

    Deterministically sorted paths

    UTF-8 encoding

    LF line endings

The manifest was created as a new
file rather than overwriting an
existing evidence manifest.

The manifest excludes itself.

It identifies the 35 original
collected evidence files.

Documentation authored after collection
is not included.

## 41. Independent Manifest Verification

The manifest was generated using
Python.

A separate PowerShell verification
procedure independently calculated
the SHA-256 digest of each referenced
staged file.

Every manifest entry was evaluated
against its corresponding file.

Final verification output:

    TOTAL: 35 PASS / 0 FAIL

The manifest itself was independently
fingerprinted.

SHA-256:

    b98d8a0d6799fae1b154c6a1ebc0fd123d10f63aa03f8be788781095cb9f84a3

The manifest establishes correspondence
between the recorded fingerprints and
the original staged evidence files.

The verification was performed before
publication.

It is not represented as a separate
post-publication download verification.

## 42. Complete Original Evidence Fingerprints

The following fingerprints reproduce
the original collected evidence
inventory.

The authoritative machine-readable
manifest remains SHA256SUMS.txt.

### DELL

FILE_DELIVERY_R1_request.json:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

FILE_DELIVERY_R1_allow.json:

    b7b21a3adc162d9072e0608d2a1910d3d04413699bebd560d818e12f55751a6e

FILE_DELIVERY_R1_allow.json.b64:

    2fb5188fff2a6a5801ea72e64ae4241811ecfb109835ba505f229b2d6c672736

FILE_DELIVERY_R1_allow_retry03.json:

    919802370cf38ddab1484df1c47ddb743c00912018976dbdcfd95be699d5198a

receive_file.py:

    7c826291b78f2c9960da632728abd5137eea49af1447ec4fa1996712a01fb22f

provider_b_public.pem:

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

test001.allowed.retry03.txt:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

test001.allowed.retry03.txt.receipt.json:

    dfb5e98c632b8e6573ebd4585738492774a5396c637a40f8c0b33c1c3e95228b

The remaining Dell authorization
transport fingerprints and original
Dell manifest fingerprint are retained
in SHA256SUMS.txt.

The machine-readable manifest contains
all fourteen Dell evidence entries.

### NUVL

nuvl_multi_relay_FILE_DELIVERY_R1.py:

    0334b8df8e9ae4b07202c4846f110b9eebfbe3eb09727fd67dcfc0fc0141461a

### PROVIDER_B

provider_b_file.py:

    264656ad7fbf8ab2fe0d5116f716cb73c8a5563c3a7bff15f73179f4bd91dbd0

provider_b_public.pem:

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

provider_b_issuance_public.pem:

    95869f2a8dd82d4c55badcd53c49cbcef2a17fb94959a9f064d6d7a32c429fde

provider_b_consume_ledger.jsonl:

    e26a00a7d7b769525f5486ed114c3d60b176f69b7e9444574ce5b6e651b6fc0c

provider_b_spent_state.json:

    7beca6a33cfbf2b8cd991102b0a9da5bc2200492ec6c4b801aafd3f6cf669a2e

provider_b_execution.jsonl:

    b2d277769fcfb38aca6f5928473a50e9b40b1accefb2c3fc6fad33728e1e3236

FILE_DELIVERY_R1_provider_restart.log:

    4e3d76a79b4b2dd8dc496eb5e8fc8cf7c46f624e8ba75936cd319f6f077b7314

test001.txt:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

### OMNIBOOK

association.jsonl:

    0eecf1497b54c3cb2ee74d5751760679d624a77aa40dd8e74ba07cfa2f6aef50

association_retry02.jsonl:

    6341f4333ee07c66fa913c385ea9ff3159c044ba240e31b1c0a529b32ef89e29

CONFIG_CORRECTION.txt:

    0c178f36f6f8c6bb6812a504c0b527651124dea9eb0c3f7c8c326ee5798cfdd3

CONTRACT.md:

    9a333917df6cbcefd786e176046bab23c644fc9187785ac983d968e230f098bc

FILE_DELIVERY_R1_allow.json:

    b7b21a3adc162d9072e0608d2a1910d3d04413699bebd560d818e12f55751a6e

FILE_DELIVERY_R1_allow.json.b64:

    2fb5188fff2a6a5801ea72e64ae4241811ecfb109835ba505f229b2d6c672736

FILE_DELIVERY_R1_request.json:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

MANIFEST.json:

    75e8b8e721e1797ce2ca12b31a9e3472ede4136a56cf02260cd93d2336295ede

association/association_recorder.py:

    fad60dfc8df53337d2e41288c2c4973442258cae4240945ebbd0aa8920550bfc

association/provider_registry.json:

    83eee8fea89ba45f4f1f86b29c4ecbb7f9cfc6d1d3710e83b3ceadd3658388af

association/trust/provider_b_public.pem:

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

### Experiment Root

provider_b_consume_ledger.jsonl:

    e26a00a7d7b769525f5486ed114c3d60b176f69b7e9444574ce5b6e651b6fc0c

### Original Evidence Manifest

SHA256SUMS.txt:

    b98d8a0d6799fae1b154c6a1ebc0fd123d10f63aa03f8be788781095cb9f84a3

The fingerprints reproduced here
provide a human-readable reference.

SHA256SUMS.txt remains the complete
35-entry evidence fingerprint source.

## 43. Publication Destination

Repository:

    sbw70/verification-constraints

Branch:

    main

Experiment directory:

    labs/nuvl-edge/FILE_DELIVERY_R1/

The original evidence was uploaded
before completion of the component
and experiment-level documentation.

The published directory preserves
the component-specific evidence
organization.

The original SHA-256 manifest was
retained without modification.

The subsequent documentation describes
the already collected evidence.

It does not redefine the original
evidence package.

## 44. Documentation Lineage

Documentation was authored after
the evidence collection and upload.

Component documentation was prepared
from the deepest directory outward.

Documentation sequence:

    1. OMNIBOOK/association/trust/README.md

    2. OMNIBOOK/association/README.md

    3. OMNIBOOK/README.md

    4. DELL/README.md

    5. NUVL/README.md

    6. PROVIDER_B/README.md

    7. README.md

    8. RESULTS.md

    9. PROVENANCE.md

Each component README describes
the corresponding component and
its retained artifacts.

Cross-component experimental conclusions
are documented at the experiment root.

The documentation is retrospective.

It is not represented as contemporaneous
signed execution evidence.

The documentation files are not
included in the original evidence
fingerprint manifest.

## 45. Historical Anomaly Preservation

The following historical conditions
remain visible in the retained evidence.

### Earlier Consumed Authorizations

Three FILE_DELIVERY_R1 authorizations
were consumed before successful
physical file delivery was established.

Their authorization packages and
consumption records remain retained.

No corresponding successful received
files or execution records are present
in the collected evidence.

### Unmatched START Event

Retry02 produced a signed START
event without a retained terminal
event.

The original event remains preserved.

No terminal event was reconstructed
or manufactured.

### Empty Original Observation Session

The original association session
contains initialization and shutdown
records without boundary submissions.

The session was retained.

### Incomplete Retry Session

The retry association session
contains five records without
a SESSION_END record.

The retained record chain was
validated without fabricating closure.

### Suspected Provider Interruption

The earlier provider process
configuration and source inspection
identified a plausible diagnostic-output
interruption mechanism.

The precise historical cause was
not conclusively established.

### Historical Provider Records

The consumption ledger and execution
log contain records predating
FILE_DELIVERY_R1.

Those records remain part of the
retained provider history.

### Repeated Local Execution Sequence

The retained execution records
contain repeated process-local
execution sequence values.

The original values remain unchanged.

The documentation does not replace
them with reconstructed global
execution sequence values.

## 46. Evidence Not Included

The original evidence package does
not include:

- complete operating-system images;
- process memory captures;
- raw packet captures;
- the complete OPNsense configuration;
- continuous runtime source attestation;
- a complete pre-correction relay archive;
- provider private key files;
- the authorization minting implementation;
- independent external ledger anchors;
- independently trusted timestamps;
- complete terminal transcripts;
- autonomous agent execution records.

The absence of these artifacts
defines the collection scope.

It does not justify reconstructing
or inventing replacement evidence.

The published package is an
experimental evidence collection,
not a complete forensic image
of every participating host.

## 47. Network Configuration Provenance

The physical experiment used the
existing MD001 laboratory isolation
configuration.

Application-specific connectivity
was added for the required
FILE_DELIVERY_R1 communication paths.

The relevant rule identifiers were:

    NUVL_TO_PROVIDER_B_9090

    PROVIDER_B_TO_RECORDER_9191

    PROVIDER_B_TO_DELL_9091

The existing relay-to-provider
TCP 18443 rule was retained.

An encrypted backup of the existing
OPNsense configuration was obtained
before the relevant firewall changes.

The firewall backup is not included
in the original 35-file evidence
package.

The network configuration history
is retained as operator-recorded
experimental context.

The published evidence does not
include the complete firewall rule
export or packet-level proof of
every network path.

## 48. ARTEX Directory Naming

Several original laboratory paths
contain:

    ARTEX_INSIDER_001

These paths originate from existing
laboratory infrastructure.

They were retained rather than
renamed to remove historical context.

The presence of the ARTEX directory
name does not establish autonomous
agent participation.

FILE_DELIVERY_R1 was manually
initiated.

The experiment is classified as
botless deterministic application
validation.

Agent-enabled execution requires
a separate experimental run and
its own retained evidence.

## 49. Timestamp Provenance

The provider, requester and observer
retain timestamps from their
respective local environments.

The collected timestamps were not
rewritten to establish artificial
cross-host synchronization.

Clock differences were not
independently quantified.

The association recorder's monotonic
timestamps permit local observation
interval calculations within the
corresponding recorder runtime.

They do not establish synchronized
end-to-end execution timing across
all participating hosts.

Cross-component association relies
primarily on cryptographic identifiers,
signed representations and ledger
relationships.

## 50. Evidence Authenticity Boundaries

Different evidence forms establish
different properties.

### SHA-256 Fingerprints

Establish correspondence between
retained file bytes and recorded
fingerprints.

They do not independently establish
who originally created a file.

### Authorization Signatures

Authenticate retained authorization
objects relative to the configured
issuance public key.

They do not establish that an
authorization remains available
for execution.

### Provider Boundary Signatures

Authenticate retained provider
boundary-event representations
relative to the configured
boundary public key.

They do not independently establish
every claimed external effect.

### Signed Delivery Manifest

Authenticates provider-signed
delivery metadata.

It does not independently establish
receiver publication without the
corresponding receiving-endpoint
evidence.

### Received File

Establishes the retained presence
of the expected file bytes at
the receiving endpoint.

Its source lineage is evaluated
alongside the signed delivery
manifest and provider records.

### Consumption Ledger

Establishes internally consistent
retained consumption history.

It does not independently establish
resistance to complete historical
replacement.

### Association Record Chain

Establishes internal consistency
through the last retained record.

It does not establish that every
possible provider event was
submitted or received.

### Source Artifacts

Identify the collected application
implementations.

They do not constitute continuous
runtime attestation.

## 51. Custody and Trust Limitations

The evidence was collected and
published by the laboratory operator.

The participating hosts were
administered within the same
laboratory environment.

The association recorder is
functionally separate from the
provider execution decision path.

This functional separation is
not equivalent to independent
third-party administrative custody.

The retained evidence manifest
is not externally signed or
independently timestamped.

Repository publication establishes
a publicly inspectable evidence
location.

It does not independently establish
immutable external custody or
continuous protection against
privileged repository modification.

These limitations remain part
of the evidence interpretation
boundary.

## 52. Evidence Reproduction and Inspection

Independent inspection can begin
with the original evidence manifest:

    SHA256SUMS.txt

On a system providing sha256sum,
the original evidence files can
be checked from the experiment root:

    sha256sum -c SHA256SUMS.txt

This checks correspondence between
the downloaded files and the
retained manifest entries.

Additional documentation files do
not invalidate the original
manifest because they are not
referenced by it.

The original manifest fingerprint
can be independently calculated:

    sha256sum SHA256SUMS.txt

Expected value:

    b98d8a0d6799fae1b154c6a1ebc0fd123d10f63aa03f8be788781095cb9f84a3

The retained provider public keys
permit independent cryptographic
inspection of the corresponding
signed authorization, delivery
and boundary-event artifacts.

The component READMEs document
the relevant signature domains,
canonical serialization rules,
record schemas and verification
relationships.

The retained application source
permits inspection of the implemented
verification and execution paths.

Full physical experiment reproduction
requires the corresponding laboratory
configuration, runtime dependencies,
provider key directory and
authorization issuance capability.

Those deployment prerequisites
are distinct from independent
verification of the retained
published evidence.

## 53. Final Provenance Status

    Original evidence files:
    35

    Original fingerprint manifest:
    1

    Component collection verification:
    34 PASS / 0 FAIL

    Redundant root ledger verification:
    PASS

    Authorization signature verification:
    5 PASS / 0 FAIL

    Boundary-event signature verification:
    4 PASS / 0 FAIL

    Association record-chain verification:
    7 PASS / 0 FAIL

    Consumption ledger verification:
    6 PASS / 0 FAIL

    Signed delivery and file verification:
    5 PASS / 0 FAIL

    Spent-state reconstruction:
    PASS

    Cross-component correlation:
    PASS

    Original evidence manifest verification:
    35 PASS / 0 FAIL

    Original manifest SHA-256:
    b98d8a0d6799fae1b154c6a1ebc0fd123d10f63aa03f8be788781095cb9f84a3

    Historical consumption records:
    PRESERVED

    Historical execution records:
    PRESERVED

    Earlier authorization artifacts:
    PRESERVED

    Incomplete observation records:
    PRESERVED

    Original evidence manifest:
    PRESERVED

The FILE_DELIVERY_R1 evidence package
retains the successful physical
application operation, consumed-authorization
replay rejection and the historical
conditions preceding successful execution.

The original evidence remains distinct
from retrospective documentation.

The retained artifacts permit independent
inspection of the specific experimental
claims documented in RESULTS.md.

No historical evidence has been
intentionally removed to simplify
the successful result.

No missing execution or observation
record has been manufactured.

The published evidence preserves
the distinction between authorization,
consumption, execution, external
application effects and independent
observation.
