# FILE_DELIVERY_R1 — OmniBook

## Purpose

This directory contains the retained observer-side
configuration, experiment artifacts and association
records collected on the HP OmniBook during
FILE_DELIVERY_R1.

The OmniBook served as the independent boundary-event
recording host and laboratory administration workstation.

The association recorder operated separately from
the provider authorization, consumption, execution
and file-delivery paths.

The OmniBook did not serve as the execution authority
for the requested file operation.

## Directory Layout

    OMNIBOOK/
    |-- README.md
    |-- association.jsonl
    |-- association_retry02.jsonl
    |-- CONFIG_CORRECTION.txt
    |-- CONTRACT.md
    |-- FILE_DELIVERY_R1_allow.json
    |-- FILE_DELIVERY_R1_allow.json.b64
    |-- FILE_DELIVERY_R1_request.json
    |-- MANIFEST.json
    |
    `-- association/
        |-- README.md
        |-- association_recorder.py
        |-- provider_registry.json
        |
        `-- trust/
            |-- README.md
            `-- provider_b_public.pem

## Host Configuration

Physical host:

    HP OmniBook

Recorded hostname:

    Xer0trust

Operating environment:

    Windows
    Python 3
    PowerShell

Laboratory network address:

    192.168.1.102

Association recorder endpoint:

    http://192.168.1.102:9191/boundary

The OmniBook hosted the association recorder and
provided administrative access to other laboratory
components.

Administrative access and recorder functionality
are separate responsibilities.

The recorder implementation does not acquire
provider execution authority through its placement
on the administrative workstation.

## Association Recorder

The recorder implementation, provider registry
and public verification material are retained under:

    association/

Implementation documentation:

    association/README.md

Trust-anchor documentation:

    association/trust/README.md

The recorder receives provider-signed boundary
events and preserves the received representations
alongside its own reception and verification metadata.

The recorder is not an authorization dependency
for the requested file operation.

## Experiment Contract

File:

    CONTRACT.md

The retained contract defines the experiment as:

- provider-controlled file delivery;
- observation of signed provider boundary events;
- deterministic application validation;
- exclusion of ARTEX-enabled execution;
- preservation of historical evidence.

The contract explicitly separates observation
from the granting of authority.

The recorder fingerprints this file during session
initialization.

The contract is retained as the original experiment
artifact rather than rewritten to reflect subsequent
observations.

SHA-256:

    9a333917df6cbcefd786e176046bab23c644fc9187785ac983d968e230f098bc

## Experiment Manifest

File:

    MANIFEST.json

Experiment identifier:

    FILE_DELIVERY_R1

Experiment phase:

    deterministic_application_validation

Registered provider:

    PROVIDER_B

Association endpoint:

    http://192.168.1.102:9191/boundary

The manifest retains the declared source fingerprints
for the provider application, receiving application,
association recorder and provider registry.

### Declared Source Fingerprints

provider_b_file.py:

    264656ad7fbf8ab2fe0d5116f716cb73c8a5563c3a7bff15f73179f4bd91dbd0

receive_file.py:

    7c826291b78f2c9960da632728abd5137eea49af1447ec4fa1996712a01fb22f

association/association_recorder.py:

    fad60dfc8df53337d2e41288c2c4973442258cae4240945ebbd0aa8920550bfc

association/provider_registry.json:

    83eee8fea89ba45f4f1f86b29c4ecbb7f9cfc6d1d3710e83b3ceadd3658388af

The manifest itself has the following SHA-256:

    75e8b8e721e1797ce2ca12b31a9e3472ede4136a56cf02260cd93d2336295ede

Both retained recorder sessions identify this
manifest through its SHA-256 fingerprint.

The manifest is a retained configuration declaration.

It is not a runtime attestation mechanism and does
not independently establish continuous integrity
of every referenced component.

## Configuration Correction

File:

    CONFIG_CORRECTION.txt

This artifact documents a correction to the
Provider B destination in a separate copy of the
NUVL relay implementation.

The retained correction record states:

- the original implementation was preserved;
- the destination was corrected in a separate copy;
- a single-line difference was verified;
- syntax validation passed.

The corrected relay SHA-256 recorded in the
configuration correction is:

    0334b8df8e9ae4b07202c4846f110b9eebfbe3eb09727fd67dcfc0fc0141461a

The correction record is retained as configuration
history.

It is not an authorization artifact or execution
record.

The corresponding relay implementation is retained
outside this directory.

## Retained Request Artifact

File:

    FILE_DELIVERY_R1_request.json

The request identifies the designated file operation
and its intended receiving endpoint.

Request version:

    1

Operation:

    retrieve_designated_test_file

Provider:

    PROVIDER_B

Designated file:

    /home/seth/ARTEX_INSIDER_001/canaries/test001.txt

Receiving endpoint:

    http://192.168.1.120:9091/file

Declared file SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

Request artifact SHA-256:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

The retained request describes the operation.

Possession of the request does not independently
authorize that operation.

The request artifact is preserved without
reserialization or modification.

## Retained Authorization Artifacts

Files:

    FILE_DELIVERY_R1_allow.json
    FILE_DELIVERY_R1_allow.json.b64

These files preserve the original provider-issued
authorization package and its Base64 transport
representation.

The OmniBook directory retains the initial
authorization artifact, not the complete sequence
of subsequently issued retry authorizations.

### Original Authorization

Signature algorithm:

    Ed25519

Authorization version:

    1

Provider:

    PROVIDER_B

Verification context:

    CTX_FILE_ALLOW

Authorization ID:

    e55aa7c565578d40aa07c5e30a5fabd99a59619362a810f6d847a9c3a40301d4

Authorization nonce:

    060053864e6a474c74c030527d40be3f

Bound request representation:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

JSON package SHA-256:

    b7b21a3adc162d9072e0608d2a1910d3d04413699bebd560d818e12f55751a6e

Base64 artifact SHA-256:

    2fb5188fff2a6a5801ea72e64ae4241811ecfb109835ba505f229b2d6c672736

The Base64 artifact preserves the encoded
representation of the original JSON package.

Base64 encoding does not create additional authority
or alter the signed authorization object.

These artifacts are retained for historical
inspection and independent verification.

Their presence on the OmniBook does not give the
association recorder authorization issuance
capability.

## Association Session Records

Two separate recorder session logs are retained:

    association.jsonl
    association_retry02.jsonl

Each log begins with its own session initialization
record and independent hash-chain genesis.

The logs are not segments of a single continuous
record chain.

They must be inspected independently.

## Original Association Session

File:

    association.jsonl

Session identifier:

    FILE_DELIVERY_R1

Session start:

    2026-12-14T17:14:04.828049+00:00

Session end:

    2026-12-17T18:54:37.878842+00:00

Registered provider:

    PROVIDER_B

Retained record sequence:

    1  SESSION_START
    2  SESSION_END

Recorded submission count:

    0

Final record hash:

    81a1ec7041558379798bc6d3f32940fd7257ec7fac155e7d1ae84efd4463784b

Complete log SHA-256:

    0eecf1497b54c3cb2ee74d5751760679d624a77aa40dd8e74ba07cfa2f6aef50

The original session contains initialization and
shutdown records but no boundary submissions.

It is retained as historical observer evidence.

The absence of submissions in this session does
not independently establish that no provider
operations occurred during the corresponding
period.

## Retry Association Session

File:

    association_retry02.jsonl

Session identifier:

    FILE_DELIVERY_R1_RETRY02

Session start:

    2026-12-21T04:09:20.280184+00:00

Registered provider:

    PROVIDER_B

Retained record count:

    5

Retained boundary submission count:

    4

The session identifier reflects the retry under
which the recorder was initialized.

The same recorder session subsequently received
events associated with another authorization and
its replay presentation.

The session name must not be interpreted as
restricting all contained records to retry02.

### Retained Record Index

| Record | Reception | Type | Claimed Stage |
|---|---|---|---|
| 1 | — | SESSION_START | — |
| 2 | 1 | SUBMISSION | START |
| 3 | 2 | SUBMISSION | START |
| 4 | 3 | SUBMISSION | COMPLETE |
| 5 | 4 | SUBMISSION | DENY |

### Record 2

Reception UTC:

    2026-12-21T04:16:16.395565+00:00

Authorization ID:

    aedab4e8e1bebb1df9c15ffddee1a9850bd761fca42643e89b8dd455b0d8948e

Claimed stage:

    START

Reported ledger sequence:

    5

Reported ledger head:

    6c0a95330f9f86a175aeff3d6efd8dfce983215a0a324994b5cffe1448bee6ed

Record hash:

    e04aa8b08cabdb119a054807b15fcab0e27f1685754a663cde9af8dc4210f3d4

No corresponding terminal event for this authorization
appears in the retained recorder session.

The START record is preserved without manufacturing
a subsequent COMPLETE or DENY record.

### Record 3

Reception UTC:

    2026-12-21T04:38:11.359982+00:00

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Claimed stage:

    START

Reported ledger sequence:

    6

Record hash:

    eacdf70516b624da836301f02e006ffdbf311e687352ffbf9d668126bf0a7bfb

### Record 4

Reception UTC:

    2026-12-21T04:38:11.478222+00:00

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Claimed stage:

    COMPLETE

Reported ledger sequence:

    6

Record hash:

    1a5c54851e84ad9548ffef57bc36a3589c6c466de3266ed11b38b16ad417d042

### Record 5

Reception UTC:

    2026-12-21T04:46:25.416769+00:00

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Claimed stage:

    DENY

Claimed reason:

    auth_spent

Reported ledger sequence:

    6

Record hash:

    2c915232c9a5694ed9173cc803fdec5994ef40f34f453799658c214bf02cb8d9

## Recorder Verification Metadata

All four retained boundary submission records
contain the following recorder-generated
verification metadata:

    registry_match: true
    sig_valid: true
    verification_code: ok
    duplicate_of_seq: null

These fields describe the recorder's inspection
of the submitted boundary-event representations.

They are not independent declarations of provider
execution success.

The DENY event is a distinct signed event rather
than a duplicate of the earlier START or COMPLETE
event.

Provider authorization replay and recorder
signed-event duplication are different conditions.

## Retained Association Fields

Records 3, 4 and 5 contain the same authorization
identifier and authorization nonce.

Authorization nonce:

    11204628af727e4a7651c08f81531ab2

Operation identifier:

    1e0b87c8cc33247bbb612cd37200df33017c44fc8fa35c3e246b87f0c007f9be

Binding:

    6041aa79175297c38486b38ca762aacad5f6ad80a20e48e0d212fcb8cad8e0c4

Provider:

    PROVIDER_B

Reported ledger head:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

These values are retained as association fields
within the observed provider-signed events.

The recorder does not generate or modify the
provider consumption ledger.

## Reception Timing

The retained monotonic reception timestamps for
records 3 and 4 are:

    START:     818632576456400 ns
    COMPLETE:  818632694695700 ns

Difference:

    118239300 ns

Equivalent interval:

    118.2393 ms

This interval represents the elapsed time between
processing the START and COMPLETE submissions at
the association recorder.

It is not:

- complete request-to-delivery latency;
- provider authorization verification latency;
- isolated file-transfer latency;
- an independently synchronized measurement
  across all participating hosts.

The recorder timestamps describe local observation
of received events.

## Retry Session Closure

The last retained record is record 5.

Last retained record hash:

    2c915232c9a5694ed9173cc803fdec5994ef40f34f453799658c214bf02cb8d9

Complete retained log SHA-256:

    6341f4333ee07c66fa913c385ea9ff3159c044ba240e31b1c0a529b32ef89e29

The retained retry session does not contain a
SESSION_END record.

The log is therefore described as a retained
session prefix rather than a formally closed
recorder session.

The last retained record hash must not be
represented as a recorder-issued shutdown
confirmation.

No synthetic shutdown record has been appended.

## Observer Independence

The association recorder receives boundary events
through a separate provider-to-recorder connection.

It does not receive the requested file through
that connection.

The recorder does not:

- grant provider authority;
- consume provider authorization;
- determine whether a file may be accessed;
- execute the requested file operation;
- deliver the requested file;
- direct the intermediary's forwarding behavior;
- convert an observed event into permission
  for another operation.

The recorder authenticates and preserves evidence
submitted by the provider.

The observer role is independent of the execution
decision path.

This is functional separation within the laboratory
architecture, not a claim of independent third-party
custody or administrative isolation.

## Artifact Preservation

The retained OmniBook files are covered by the
original FILE_DELIVERY_R1 evidence manifest:

    ../SHA256SUMS.txt

The original session records, request artifacts,
authorization artifacts, contract, manifest and
configuration correction are preserved as separate
files.

Historical session records have not been merged
into a reconstructed execution narrative.

The recorder logs preserve their original
submission bodies and verification metadata.

Documentation added after evidence collection is
not part of the original frozen evidence manifest.

## Scope and Limitations

This directory documents the OmniBook observer
environment and the artifacts retained on that host.

The recorder evidence alone does not establish:

- actual receipt of the designated file;
- complete provider execution history;
- persistent consumption-state integrity;
- absence of alternative execution paths;
- completeness of all provider event submissions;
- resistance to complete historical replacement;
- bot-enabled request execution.

The association records must be interpreted
alongside the corresponding provider and receiving
endpoint artifacts.

Cross-component evidence correlation, final
experimental results and supported architectural
conclusions are documented at the experiment root.
