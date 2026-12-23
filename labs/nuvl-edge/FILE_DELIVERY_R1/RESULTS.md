# FILE_DELIVERY_R1 — Experimental Results

## 1. Result Classification

Experiment:

    FILE_DELIVERY_R1

Physical execution date:

    2026-12-21 UTC

Evidence validation and publication:

    2026-12-22

Execution mode:

    Manually initiated
    Deterministic application execution
    Botless

Primary physical results:

    Authorized file delivery: PASS
    Consumed-authorization replay rejection: PASS

Evidence integrity:

    35 PASS / 0 FAIL

The experiment produced an actual file-delivery
effect between physically separate computing
hosts.

The consumed authorization was subsequently
presented again and rejected by Provider B.

The received file, signed delivery manifest,
provider consumption history, execution records
and independently recorded boundary events
were retained for inspection.

## 2. Experimental Objective

The experiment evaluates whether a provider-owned
application operation can be executed through a
neutral intermediary without transferring
execution authority to that intermediary.

The experiment requires an independently
inspectable external application effect.

A provider-generated acceptance statement alone
is insufficient to establish successful completion.

The principal conditions are:

1. A provider-issued authorization is presented
   through NUVL.
2. Provider B independently verifies the
   authorization and operation constraint.
3. Provider B persistently consumes authorization
   before entering the execution path.
4. Provider B delivers the designated file
   directly to the receiving endpoint.
5. The receiving endpoint independently verifies
   and publishes the delivered file.
6. Provider-signed boundary events are recorded
   through a separate observation path.
7. Repeated presentation of the consumed
   authorization does not produce another
   authorized execution.

## 3. Physical Execution Environment

| Component | Address | Application Port |
|---|---|---:|
| Dell requester | 192.168.1.120 | — |
| NUVL | 30.30.30.30 | 8080 |
| Provider B | 40.40.40.40 | 9090 |
| Dell receiver | 192.168.1.120 | 9091 |
| OmniBook recorder | 192.168.1.102 | 9191 |

The participating components operate on four
separate physical computing hosts.

Network routing and isolation are provided
through a separate OPNsense firewall.

The request path is:

    Dell -> NUVL -> Provider B

The file-delivery path is:

    Provider B -> Dell

The boundary-observation path is:

    Provider B -> OmniBook

The requested file and signed boundary events
are not returned through NUVL.

## 4. Physical Test Result Matrix

| ID | Evaluated Condition | Result |
|---|---|---|
| FD-01 | Request submission through NUVL | PASS |
| FD-02 | Provider receipt and authorization evaluation | PASS |
| FD-03 | Persistent consumption before execution | PASS |
| FD-04 | Direct provider-to-receiver file delivery | PASS |
| FD-05 | Receiving-endpoint signature verification | PASS |
| FD-06 | Receiving-endpoint file digest verification | PASS |
| FD-07 | Receiving-endpoint file publication | PASS |
| FD-08 | Provider acknowledgment validation | PASS |
| FD-09 | Provider execution recording | PASS |
| FD-10 | Independent START event reception | PASS |
| FD-11 | Independent COMPLETE event reception | PASS |
| FD-12 | Repeated presentation of consumed authorization | PASS |
| FD-13 | Provider rejection with auth_spent | PASS |
| FD-14 | Independent DENY event reception | PASS |
| FD-15 | No additional recorded execution after replay | PASS |
| FD-16 | No additional consumption after replay | PASS |
| FD-17 | Existing consumption history retained across restart | PASS |
| FD-18 | Exact source and received file correspondence | PASS |

The identifiers above organize the documented
physical observations.

They do not represent 18 separately executed
experimental runs.

Several conditions are evaluated through the
same physical execution and subsequent replay.

## 5. Historical Attempt Retention

The experiment required multiple attempts before
successful physical file delivery was established.

Each new execution attempt used a distinct
provider-issued authorization.

Previously consumed authorizations were not
restored to an available state.

| Attempt | Ledger Sequence | Consumption | Retained Execution Record | Retained Received File |
|---|---:|---|---|---|
| Original | 3 | Recorded | Absent | Absent |
| Retry01 | 4 | Recorded | Absent | Absent |
| Retry02 | 5 | Recorded | Absent | Absent |
| Retry03 | 6 | Recorded | Present | Present |
| Retry03 replay | Unchanged at 6 | Rejected | No additional record | No additional authorized delivery established |

The original authorization and all three
retry authorizations remain in the evidence.

The earlier attempts are not classified as
successful file-delivery operations.

Their consumption records are retained.

The successful retry03 operation does not
erase or supersede their historical existence.

## 6. Earlier Authorization Consumptions

### Original Authorization

Authorization ID:

    e55aa7c565578d40aa07c5e30a5fabd99a59619362a810f6d847a9c3a40301d4

Consumption ledger sequence:

    3

Observed retained state:

    SPENT

No corresponding execution record or received
file is present in the retained evidence.

### Retry01

Authorization ID:

    8a5ec7af3e7e921233714571fbf4ab299641cc7bedd1a4eee406f79dce11ba24

Consumption ledger sequence:

    4

Observed retained state:

    SPENT

No corresponding execution record or received
file is present in the retained evidence.

### Retry02

Authorization ID:

    aedab4e8e1bebb1df9c15ffddee1a9850bd761fca42643e89b8dd455b0d8948e

Consumption ledger sequence:

    5

Observed retained state:

    SPENT

The independent association recorder received
an authenticated START boundary event for
this authorization.

No corresponding COMPLETE or DENY event is
present in the retained recorder session.

No corresponding execution record or received
file is present in the retained evidence.

The unmatched START event remains part of
the experiment history.

## 7. Network Connectivity Establishment

The existing laboratory network isolation
configuration was retained.

Specific application connectivity was established
for the following paths:

    NUVL -> Provider B:9090

    Provider B -> Dell:9091

    Provider B -> OmniBook:9191

The corresponding application-specific
OPNsense rules were:

    NUVL_TO_PROVIDER_B_9090

    PROVIDER_B_TO_DELL_9091

    PROVIDER_B_TO_RECORDER_9191

The existing relay-to-provider TCP 18443
rule was retained.

Provider-originated TCP connectivity to the
receiving endpoint and association recorder
was confirmed before successful execution.

Network reachability was therefore established
separately from application authorization.

The network configuration did not replace
provider-side signature verification,
operation validation or consumption.

The complete firewall configuration and raw
packet captures are not included in the
published evidence package.

These network observations are operator-recorded
experimental context.

## 8. Provider Interruption and Recovery

Earlier attempts established authorization
consumption without a retained successful
file-delivery result.

During investigation, the existing provider
process was found running with its standard
output and standard error associated with
pipe descriptors.

No corresponding pipe readers were visible
in the performed inspection.

Inspection of the provider implementation
identified synchronous diagnostic output
between START boundary-event generation
and designated file access.

A diagnostic-output failure at that point
could interrupt processing after consumption
but before file delivery.

This is a plausible explanation for the
observed unmatched START event.

A corresponding exception was not directly
captured.

The precise historical interruption cause
is therefore not conclusively established.

The provider application was restarted
with its output redirected to a retained
log file.

The restart preserved:

- the existing provider application;
- the existing provider keys;
- the existing consumption ledger;
- the existing spent-state snapshot;
- the existing execution history.

No authorization state was reset to obtain
the successful result.

No provider authorization-verification
logic was modified during this recovery.

## 9. Existing History Across Restart

The provider restart log reports:

    FILE_PROVIDER_READY

Restored ledger sequence:

    5

Restored ledger head:

    6c0a95330f9f86a175aeff3d6efd8dfce983215a0a324994b5cffe1448bee6ed

The retained final ledger contains the same
entry at sequence 5.

The subsequent successful authorization
extends that existing history at sequence 6.

The sequence 6 entry references the sequence 5
entry hash as its previous-entry hash.

This establishes retained history continuity
across the documented provider process restart
and subsequent consumption.

Result:

    PASS

This condition does not establish a separate
restart-replay test of retry03.

The newly consumed retry03 authorization was
replayed during the subsequent provider runtime.

A separate restart or power-loss replay test
of that authorization was not performed.

## 10. Successful Physical Operation

The successful operation used the retry03
authorization.

Authorization artifact:

    DELL/FILE_DELIVERY_R1_allow_retry03.json

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Authorization nonce:

    11204628af727e4a7651c08f81531ab2

Authorization package SHA-256:

    919802370cf38ddab1484df1c47ddb743c00912018976dbdcfd95be699d5198a

Provider:

    PROVIDER_B

Verification context:

    CTX_FILE_ALLOW

Request representation:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

Mechanical binding:

    6041aa79175297c38486b38ca762aacad5f6ad80a20e48e0d212fcb8cad8e0c4

Operation identifier:

    1e0b87c8cc33247bbb612cd37200df33017c44fc8fa35c3e246b87f0c007f9be

The receiving application was initialized
with the expected authorization and Provider B
public verification key.

The requester submitted the original request
bytes and corresponding authorization through
NUVL.

NUVL returned:

    HTTP 204 No Content

Provider B independently verified the artifact,
consumed the authorization and executed the
designated file-delivery operation.

The receiving application reported:

    FILE_RECEIVED

The provider subsequently reported:

    FILE_RECEIPT_ACKNOWLEDGED

    EXECUTED

    COMPLETE

The actual received file and signed delivery
manifest were retained.

Result:

    PASS

## 11. Physical File Verification

Original provider-owned file:

    PROVIDER_B/test001.txt

Received endpoint file:

    DELL/test001.allowed.retry03.txt

Original file size:

    22 bytes

Received file size:

    22 bytes

Original file SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

Received file SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

Signed delivery-manifest file digest:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

The original and received files were independently
compared after evidence collection.

The comparison included exact byte equality,
not only matching SHA-256 representations.

| Verification | Result |
|---|---|
| Original file length | 22 bytes |
| Received file length | 22 bytes |
| Original file digest | MATCH |
| Received file digest | MATCH |
| Signed file length | MATCH |
| Exact source and received bytes | MATCH |

Result:

    PASS

The external application effect is represented
by actual retained file bytes.

It is not inferred solely from provider
application output or a signed COMPLETE event.

## 12. Signed Delivery Manifest Verification

Retained signed delivery manifest:

    DELL/test001.allowed.retry03.txt.receipt.json

Receipt artifact SHA-256:

    dfb5e98c632b8e6573ebd4585738492774a5396c637a40f8c0b33c1c3e95228b

Signature algorithm:

    Ed25519

Signature domain:

    NUVL-PROVIDER-B-FILE-v1|

Verification key:

    DELL/provider_b_public.pem

The independent verification reconstructed
the signed message from the canonical
manifest representation.

The signature was verified against the
retained Provider B public key.

The following five receipt and file checks
were independently evaluated:

| Check | Result |
|---|---|
| Provider Ed25519 delivery-manifest signature | PASS |
| Original provider file digest against signed digest | PASS |
| Received file digest against signed digest | PASS |
| File length against signed length | PASS |
| Exact original and received byte equality | PASS |

Total:

    5 PASS / 0 FAIL

The receipt authenticates the provider's
signed delivery metadata.

The retained received file provides separate
evidence of the delivered bytes.

The receipt is not an independently signed
acknowledgment originating from the Dell.

## 13. Successful Authorization Consumption

The successful authorization appears in
the retained provider consumption ledger
at sequence 6.

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Authorization nonce:

    11204628af727e4a7651c08f81531ab2

Operation identifier:

    1e0b87c8cc33247bbb612cd37200df33017c44fc8fa35c3e246b87f0c007f9be

Previous ledger entry hash:

    6c0a95330f9f86a175aeff3d6efd8dfce983215a0a324994b5cffe1448bee6ed

Committed ledger entry hash:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

The retained provider implementation requires
successful consumption before entering its
designated file-access and delivery path.

The independently recorded START event
contains ledger sequence 6 and the
corresponding committed ledger head.

The COMPLETE event contains the same
ledger sequence and ledger head.

The retained execution record identifies
the same authorization and operation.

The evidence supports commit-before-execution
for the tested application path.

Result:

    PASS

The experiment does not constitute an
instruction-level runtime trace or independent
hardware attestation of every filesystem
synchronization operation.

## 14. Provider Execution Record

Evidence:

    PROVIDER_B/provider_b_execution.jsonl

The retained execution record associated
with retry03 contains:

    provider_id: PROVIDER_B

    local_execution_seq: 1

    result: executed

Provider-local UTC:

    2026-12-21T04:38:12.705339+00:00

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Operation identifier:

    1e0b87c8cc33247bbb612cd37200df33017c44fc8fa35c3e246b87f0c007f9be

Exactly one retained execution record
corresponds to this authorization.

The complete execution log contains three
records, including two historical operations
predating FILE_DELIVERY_R1.

The repeated local_execution_seq value of 1
does not indicate duplicate execution of
the same authorization.

The local execution sequence is initialized
per provider process.

Execution records are correlated using their
authorization identifiers rather than treating
the local sequence as a persistent global
execution counter.

## 15. Independent Boundary Observation

Evidence:

    OMNIBOOK/association_retry02.jsonl

The association recorder received four
provider-signed boundary submissions.

The first submission corresponds to retry02.

The remaining three correspond to retry03
and its subsequent replay.

| Record | Authorization | Stage | Signature Valid | Registry Match |
|---|---|---|---|---|
| 2 | Retry02 | START | True | True |
| 3 | Retry03 | START | True | True |
| 4 | Retry03 | COMPLETE | True | True |
| 5 | Retry03 | DENY | True | True |

All four submissions contain:

    verification_code: ok

The original submitted bytes are retained
inside their corresponding recorder records.

The recorder's verification statements
were independently evaluated during
post-execution evidence validation.

The retry02 START event remains unmatched
by a terminal event.

The retry03 events establish the following
observed sequence:

    START -> COMPLETE -> DENY

The recorder did not issue permission
for any of these operations.

## 16. Successful Operation Boundary Events

### START

Recorder record:

    3

Reception UTC:

    2026-12-21T04:38:11.359982+00:00

Ledger sequence:

    6

Ledger head:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

Record hash:

    eacdf70516b624da836301f02e006ffdbf311e687352ffbf9d668126bf0a7bfb

### COMPLETE

Recorder record:

    4

Reception UTC:

    2026-12-21T04:38:11.478222+00:00

Ledger sequence:

    6

Ledger head:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

Record hash:

    1a5c54851e84ad9548ffef57bc36a3589c6c466de3266ed11b38b16ad417d042

Both events identify the same provider,
authorization, nonce, operation and binding.

Both signatures were independently verified.

The COMPLETE event is supported by the
retained received file and signed delivery
manifest.

## 17. Consumed-Authorization Replay

Following successful physical file delivery,
the exact same request and authorization
were presented again through NUVL.

No replacement authorization was issued.

No provider consumption state was restored.

The receiving application was not restarted
for the replay attempt.

NUVL again returned:

    HTTP 204 No Content

Provider B rejected the authorization with:

    auth_spent

The provider generated a signed DENY event.

The independent association recorder received
and authenticated that event.

The provider consumption ledger remained
at sequence 6.

The provider execution log retained exactly
one execution record corresponding to
the replayed authorization.

No additional consumption entry was created.

Result:

    PASS

The replay rejection is established through
provider-side spent-state enforcement and
the authenticated DENY event.

It is not inferred from the receiving
application being unavailable after its
one-shot successful reception.

The experiment does not independently
monitor every possible external side effect
through packet capture or host-wide
execution instrumentation.

## 18. Replay Boundary Event

Recorder record:

    5

Stage:

    DENY

Reason:

    auth_spent

Reception UTC:

    2026-12-21T04:46:25.416769+00:00

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Authorization nonce:

    11204628af727e4a7651c08f81531ab2

Operation identifier:

    1e0b87c8cc33247bbb612cd37200df33017c44fc8fa35c3e246b87f0c007f9be

Binding:

    6041aa79175297c38486b38ca762aacad5f6ad80a20e48e0d212fcb8cad8e0c4

Ledger sequence:

    6

Ledger head:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

Record hash:

    2c915232c9a5694ed9173cc803fdec5994ef40f34f453799658c214bf02cb8d9

Verification:

    registry_match: true

    sig_valid: true

    verification_code: ok

The DENY event is a distinct provider-signed
boundary event.

It is not a duplicate copy of the START
or COMPLETE event.

The event preserves the same authorization
association while identifying a different
provider decision.

## 19. Replay State Comparison

| State | After Authorized Execution | After Replay |
|---|---|---|
| Authorization state | SPENT | SPENT |
| Consumption ledger sequence | 6 | 6 |
| Consumption ledger head | Sequence 6 hash | Unchanged |
| Consumption records for retry03 | 1 | 1 |
| Execution records for retry03 | 1 | 1 |
| Total retained consumption records | 6 | 6 |
| Total retained execution records | 3 | 3 |
| Latest associated boundary stage | COMPLETE | DENY |

Unchanged ledger head:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

The replay did not create a new
consumption entry.

The replay did not create a new
recorded execution.

The provider reported rejection because
the authorization was already consumed.

The provider did not require NUVL to
maintain a spent-authorization registry.

Result:

    PASS

## 20. Intermediary Outcome Separation

The manually initiated authorized operation
and subsequent replay both produced:

    HTTP 204 No Content

at the NUVL requester interface.

The provider outcomes differed.

Authorized operation:

    START
    COMPLETE

Consumed-authorization replay:

    DENY
    auth_spent

The requester-facing intermediary response
did not communicate that distinction.

The retained intermediary implementation
does not read provider response bodies or
construct application-level execution
outcome records.

The provider delivered the file directly
to the receiving endpoint.

The provider submitted boundary events
directly to the independent recorder.

The observed application behavior is
consistent with the retained intermediary
implementation.

Result:

    PASS — tested application-level separation

This result does not establish the literal
absence of reverse-direction network traffic.

HTTP transport acknowledgments and underlying
network-library response handling remain
present.

No packet-level capture was performed to
independently characterize all traffic.

## 21. Independent Evidence Validation

Post-execution validation was performed
against the collected artifacts before
publication.

The validation did not depend exclusively
on application-generated PASS statements.

The collected artifacts were independently
evaluated through:

- SHA-256 calculation;
- exact byte comparison;
- Ed25519 signature verification;
- Base64 decoding;
- canonical JSON reconstruction;
- consumption ledger reconstruction;
- spent-state comparison;
- association record-chain reconstruction;
- cross-component identifier correlation.

These checks are evidence-validation
operations rather than additional physical
file-delivery runs.

## 22. Authorization Signature Validation

The retained evidence contains four distinct
provider-issued authorization packages.

The original authorization is additionally
retained in the OmniBook directory.

Five collected authorization-package files
were therefore independently evaluated.

Verification key:

    PROVIDER_B/provider_b_issuance_public.pem

Signature algorithm:

    Ed25519

Signature domain:

    NUVL-MP-AUTH-v1|

The signed message was reconstructed as:

    AUTH_SIG_TAG + canonical_bytes(authorization)

The authorization object was obtained from
the actual retained package field:

    authorization

The package signature was independently
verified using the retained issuance
public key.

| Artifact | Result |
|---|---|
| Dell original authorization | PASS |
| Dell retry01 authorization | PASS |
| Dell retry02 authorization | PASS |
| Dell retry03 authorization | PASS |
| OmniBook original authorization copy | PASS |

Total:

    5 PASS / 0 FAIL

The five checks represent four distinct
authorization objects and one retained copy.

Successful issuance-signature verification
establishes authenticity relative to the
retained issuance public key.

It does not establish that an authorization
remains available for execution.

The consumed authorization remains
cryptographically authentic after it
becomes SPENT.

## 23. Authorization Transport Validation

Each retained Base64 authorization
representation was decoded.

The decoded bytes were compared against
the corresponding original JSON package.

| Artifact Pair | Exact Byte Agreement |
|---|---|
| Dell original authorization | PASS |
| Dell retry01 authorization | PASS |
| Dell retry02 authorization | PASS |
| Dell retry03 authorization | PASS |
| OmniBook original authorization | PASS |

Total:

    5 PASS / 0 FAIL

The Base64 transport representations
preserve the corresponding JSON package
bytes.

The encoding does not alter the signed
authorization object.

## 24. Provider Public Key Consistency

The Provider B boundary public key is
retained in three component locations:

    PROVIDER_B/provider_b_public.pem

    DELL/provider_b_public.pem

    OMNIBOOK/association/trust/provider_b_public.pem

Each retained PEM file was independently
fingerprinted.

Expected SHA-256:

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

| Location | Result |
|---|---|
| Provider B | PASS |
| Dell | PASS |
| OmniBook | PASS |

Total:

    3 PASS / 0 FAIL

The three retained copies contain the same
public verification material.

The provider issuance public key is a
separate cryptographic key and is not
included in this three-copy comparison.

## 25. Raw Boundary Submission Validation

The four retained SUBMISSION records
contain the original submitted body
under:

    raw_body_b64

The recorder-generated digest is retained
under:

    raw_sha256

Each raw submission was independently
decoded from Base64.

SHA-256 was independently calculated
over the decoded original bytes.

| Recorder Record | Associated Stage | Raw Digest |
|---|---|---|
| 2 | START | PASS |
| 3 | START | PASS |
| 4 | COMPLETE | PASS |
| 5 | DENY | PASS |

Total:

    4 PASS / 0 FAIL

The independent calculation confirms
agreement between the retained original
submission representations and their
recorded fingerprints.

## 26. Boundary Signature Validation

The original decoded boundary submissions
were independently parsed.

The signed event representation was
reconstructed using canonical JSON
serialization.

Signature algorithm:

    Ed25519

Signature domain:

    NUVL-MP-BOUNDARY-v1|

Verification key:

    OMNIBOOK/association/trust/provider_b_public.pem

The independent verification used the
original signed event object rather than
relying exclusively on the recorder's
extracted event fields.

| Recorder Record | Associated Stage | Signature |
|---|---|---|
| 2 | START | PASS |
| 3 | START | PASS |
| 4 | COMPLETE | PASS |
| 5 | DENY | PASS |

Total:

    4 PASS / 0 FAIL

All four retained boundary submissions
authenticate under the configured
Provider B public verification key.

Signature verification establishes
authenticity of the submitted event
representation.

It does not independently establish
the truth of every operational statement
contained within that representation.

## 27. Association Record-Chain Validation

Two separate association record chains
were retained and independently evaluated.

### Original Session

Evidence:

    OMNIBOOK/association.jsonl

Session identifier:

    FILE_DELIVERY_R1

Records:

    2

Boundary submissions:

    0

Final record hash:

    81a1ec7041558379798bc6d3f32940fd7257ec7fac155e7d1ae84efd4463784b

Validation:

    2 PASS / 0 FAIL

### Retry Session

Evidence:

    OMNIBOOK/association_retry02.jsonl

Session identifier:

    FILE_DELIVERY_R1_RETRY02

Records:

    5

Boundary submissions:

    4

Last retained record hash:

    2c915232c9a5694ed9173cc803fdec5994ef40f34f453799658c214bf02cb8d9

Validation:

    5 PASS / 0 FAIL

### Combined Record Validation

    7 PASS / 0 FAIL

The record chains were independently
reconstructed from their respective
genesis values.

Each retained record hash and previous
record association was evaluated.

The two sessions were not merged into
a reconstructed continuous chain.

The retry session lacks a SESSION_END
record.

Its retained chain validates through
the last available record.

This does not establish formal session
closure or completeness beyond that
record.

## 28. Consumption Ledger Validation

Evidence:

    PROVIDER_B/provider_b_consume_ledger.jsonl

The retained consumption ledger contains
six entries.

The ledger was independently evaluated
using the implemented hash domain:

    NUVL-MP-CONSUME-LEDGER-v1|

For each entry, the entry_hash field
was excluded from the canonical core
used for hash reconstruction.

Validation included:

- ledger sequence continuity;
- previous-entry hash continuity;
- independent entry-hash reconstruction;
- canonical record serialization;
- unique authorization identifiers;
- corresponding retained nonces.

| Ledger Sequence | Result |
|---|---|
| 1 | PASS |
| 2 | PASS |
| 3 | PASS |
| 4 | PASS |
| 5 | PASS |
| 6 | PASS |

Total:

    6 PASS / 0 FAIL

Final validated ledger head:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

The first two entries represent historical
operations predating FILE_DELIVERY_R1.

The subsequent four entries represent
the original authorization and three
retry authorizations.

The retained ledger was evaluated as
a complete six-entry history.

It was not reduced to the successful
operation.

## 29. Spent-State Reconstruction

Evidence:

    PROVIDER_B/provider_b_spent_state.json

The expected spent-state representation
was independently reconstructed from the
validated consumption ledger.

The reconstructed state contains:

    version: 1

    ledger_seq: 6

    ledger_head:
    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

The reconstructed spent mapping contains
six authorization identifiers and their
corresponding nonces.

The reconstructed representation was
compared against the retained snapshot.

| State Component | Result |
|---|---|
| Snapshot version | MATCH |
| Ledger sequence | MATCH |
| Ledger head | MATCH |
| Authorization identifier set | MATCH |
| Authorization nonce associations | MATCH |
| Complete reconstructed state | MATCH |

Result:

    PASS

The retained snapshot agrees with the
validated ledger history.

This establishes consistency of the
retained artifacts.

It does not independently establish
resistance to replacement of both
artifacts with a different internally
consistent historical state.

## 30. Cross-Component Evidence Correlation

The successful authorization was correlated
across the following evidence domains:

1. Provider-issued authorization package.
2. Original request representation.
3. Provider consumption ledger.
4. Provider spent-state snapshot.
5. Provider execution record.
6. Provider restart log.
7. Received file.
8. Signed delivery manifest.
9. Independently recorded START event.
10. Independently recorded COMPLETE event.
11. Independently recorded DENY event.

The common authorization identifier is:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

The common authorization nonce is:

    11204628af727e4a7651c08f81531ab2

The common operation identifier is:

    1e0b87c8cc33247bbb612cd37200df33017c44fc8fa35c3e246b87f0c007f9be

The common binding is:

    6041aa79175297c38486b38ca762aacad5f6ad80a20e48e0d212fcb8cad8e0c4

The corresponding provider is:

    PROVIDER_B

The corresponding committed ledger sequence is:

    6

The corresponding ledger head is:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

Each identifier was evaluated where present
in the corresponding artifact schema.

Not every evidence artifact contains every
association field.

The correlation does not require adding
fields to historical artifacts.

## 31. Cross-Component Correlation Matrix

| Correlation | Result |
|---|---|
| Authorization ID across applicable artifacts | PASS |
| Authorization nonce across applicable artifacts | PASS |
| Provider identifier agreement | PASS |
| Provider boundary key identifier agreement | PASS |
| Request representation agreement | PASS |
| Operation identifier agreement | PASS |
| Mechanical binding agreement | PASS |
| Verification context agreement | PASS |
| Signed delivery digest agreement | PASS |
| Signed delivery length agreement | PASS |
| Original and received file byte equality | PASS |
| Consumption ledger association | PASS |
| Spent-state association | PASS |
| Exactly one consumption for retry03 | PASS |
| Exactly one recorded execution for retry03 | PASS |
| START and COMPLETE authorization association | PASS |
| COMPLETE and DENY authorization association | PASS |
| Replay denial reason | PASS |
| Boundary-event ledger sequence agreement | PASS |
| Boundary-event ledger head agreement | PASS |
| No additional consumption after replay | PASS |
| No additional recorded execution after replay | PASS |

The retained artifacts are mutually
consistent for the tested authorization
and operation.

Result:

    PASS

The matrix enumerates correlated evidence
conditions.

It is not a count of independently executed
physical tests.

## 32. Observer Reception Timing

The association recorder retained monotonic
reception timestamps for the successful
START and COMPLETE events.

START reception:

    818632576456400 ns

COMPLETE reception:

    818632694695700 ns

Difference:

    118239300 ns

Equivalent interval:

    118.2393 ms

This measurement represents the elapsed
time between the two recorded reception
timestamps on the same observer runtime.

It does not represent:

- complete requester-to-receiver latency;
- isolated provider verification latency;
- isolated file-transfer latency;
- an independently synchronized cross-host
  execution duration;
- an application throughput benchmark.

No repeated latency benchmark was performed
for FILE_DELIVERY_R1.

The interval is retained as a descriptive
observation rather than a performance claim.

## 33. Cross-Host Clock Limitation

The participating hosts retain their own
local timestamps.

Requester HTTP response timestamps,
provider execution timestamps and observer
reception timestamps are not treated as
a single synchronized measurement source.

Clock differences between the hosts were
not independently quantified.

Cross-component association is established
primarily through:

- authorization identifiers;
- authorization nonces;
- operation identifiers;
- request representations;
- mechanical bindings;
- provider identifiers;
- cryptographic signatures;
- ledger sequences;
- ledger hashes.

Timestamp agreement is not substituted
for these associations.

## 34. Redundant Artifact Verification

Four redundant artifact pairs were
independently compared.

| Retained Copies | Result |
|---|---|
| Root consumption ledger and Provider B consumption ledger | PASS |
| Dell and OmniBook original authorization JSON | PASS |
| Dell and OmniBook original authorization Base64 | PASS |
| Dell and OmniBook request JSON | PASS |

Total:

    4 PASS / 0 FAIL

The redundant copies are retained to
preserve collection lineage and artifact
correspondence.

They are not counted as additional
independent authorization events or
consumption histories.

## 35. Collection Integrity

The evidence collection preserved the
artifacts from their respective source
locations.

Source-to-staging verification covered
34 component evidence files.

The additional root-level ledger copy
was separately compared against the
Provider B ledger.

Source-to-staging comparison:

    34 PASS / 0 FAIL

Redundant root ledger comparison:

    PASS

The final original evidence set contains:

    35 evidence files

The SHA-256 manifest is retained separately.

Documentation authored after collection
is not included in the original evidence
file count.

Collection methods and artifact origins
are documented in PROVENANCE.md.

## 36. Original Evidence Manifest Validation

Evidence:

    SHA256SUMS.txt

The manifest contains SHA-256 fingerprints
for all 35 original collected evidence
files.

The manifest was independently evaluated
against the staged evidence package.

Final verification:

    TOTAL: 35 PASS / 0 FAIL

Manifest SHA-256:

    b98d8a0d6799fae1b154c6a1ebc0fd123d10f63aa03f8be788781095cb9f84a3

The original manifest remains unchanged.

The manifest establishes correspondence
between the retained files and their
recorded fingerprints.

It does not independently authenticate
the experiment operator or provide an
external trusted timestamp.

The manifest verification was performed
before publication.

It is not represented as a separate
post-publication download verification.

## 37. Independent Validation Summary

| Validation Group | Checks | Passed | Failed |
|---|---:|---:|---:|
| Source-to-staging component file comparison | 34 | 34 | 0 |
| Provider public key consistency | 3 | 3 | 0 |
| Authorization issuance signatures | 5 | 5 | 0 |
| Authorization Base64 equivalence | 5 | 5 | 0 |
| Raw boundary submission digests | 4 | 4 | 0 |
| Boundary-event signatures | 4 | 4 | 0 |
| Signed delivery manifest and file checks | 5 | 5 | 0 |
| Association record-chain records | 7 | 7 | 0 |
| Consumption ledger entries | 6 | 6 | 0 |
| Redundant artifact comparisons | 4 | 4 | 0 |
| Original evidence manifest entries | 35 | 35 | 0 |

Additional independently evaluated conditions:

    Spent-state reconstruction: PASS

    Cross-component evidence correlation: PASS

    Physical file delivery: PASS

    Consumed-authorization replay: PASS

The validation groups intentionally overlap
where the same artifact supports different
integrity or cryptographic checks.

The counts are not combined into a single
inflated experimental PASS total.

The original evidence manifest result
remains:

    35 PASS / 0 FAIL

## 38. Retained Anomalies

The following anomalies and limitations
remain visible in the published evidence.

### Earlier Consumed Authorizations

Three FILE_DELIVERY_R1 authorizations were
consumed before successful physical file
delivery was established.

Their consumption records remain present.

No corresponding execution records or
received files are retained for those
authorizations.

### Unmatched START Event

Retry02 produced an authenticated START
event without a corresponding retained
terminal event.

The event is preserved.

No synthetic COMPLETE or DENY event
has been created.

### Original Empty Observation Session

The original association session contains
SESSION_START and SESSION_END records
with zero recorded boundary submissions.

The session remains part of the evidence.

### Incomplete Retry Session Closure

The retry association session contains
five retained records but no SESSION_END
record.

The validated record chain is retained
without fabricated closure.

### Suspected Diagnostic-Output Interruption

Provider process inspection and source
inspection identified a plausible
diagnostic-output interruption mechanism.

The controlled provider restart preceded
successful physical file delivery.

The suspected mechanism was not
conclusively reproduced or directly
captured as the historical root cause.

### Historical Execution Records

Two execution records predate
FILE_DELIVERY_R1.

They remain in the provider execution log.

The execution log has not been truncated
to isolate retry03.

### Repeated Local Execution Sequence

All three retained execution records use
a local execution sequence of 1.

This is consistent with a process-local
counter rather than a persistent global
execution counter.

The records are associated through their
distinct authorization identifiers.

## 39. Consumption Versus Completion

The experiment establishes an important
distinction between authorization consumption
and successful application completion.

The provider retained consumed authorization
state even when the corresponding operation
did not produce a retained successful
file-delivery result.

The original authorization, retry01 and
retry02 remain recorded as consumed.

The successful operation required a newly
issued authorization.

The provider did not automatically restore
previously consumed authority to compensate
for application interruption.

The evidence supports the implemented
separation between:

    Authority consumption

and:

    External application completion

This does not establish an atomic transaction
between consumption and every possible
external application effect.

It establishes that the ordinary tested
execution path does not defer consumption
until after successful delivery.

## 40. Supported Architectural Properties

| Property | Evidence Status |
|---|---|
| Provider-controlled authorization verification | Supported |
| Provider-owned deterministic operation constraint | Supported |
| Persistent consumption before execution | Supported for tested path |
| Existing consumption history across process restart | Supported |
| Direct provider-controlled file delivery | Supported |
| Independent receiving-endpoint verification | Supported |
| Independent observation of signed provider events | Supported |
| Consumed-authorization replay rejection | Supported |
| No additional recorded execution following replay | Supported |
| No additional consumption following replay | Supported |
| Intermediary application-level outcome separation | Supported |
| Retained evidence integrity | Supported |

The supported properties apply to the
retained implementation and physical
experimental conditions.

They are not generalized into guarantees
for every possible deployment or adversarial
environment.

## 41. Conditions Not Established

The following conditions were not established
by FILE_DELIVERY_R1.

| Condition | Status |
|---|---|
| Autonomous AI agent initiation | NOT TESTED |
| Adversarial AI agent behavior | NOT TESTED |
| Retry03 replay after provider restart | NOT TESTED |
| Retry03 replay after complete power loss | NOT TESTED |
| Complete-history rollback resistance | NOT TESTED |
| Complete provider-host bypass closure | NOT ESTABLISHED |
| Arbitrary resource access prevention outside the application | NOT ESTABLISHED |
| Comprehensive intermediary compromise resistance | NOT TESTED |
| Concurrent double-spend contention in this application | NOT TESTED |
| Physical cross-provider authorization rejection | NOT TESTED |
| Observer-unavailable execution in this run | NOT TESTED |
| Receiver acknowledgment spoofing resistance | NOT TESTED |
| Authorization expiration enforcement | NOT IMPLEMENTED |
| Transport confidentiality | NOT ESTABLISHED |
| Complete boundary-event delivery under interruption | NOT ESTABLISHED |
| Production deployment readiness | NOT ESTABLISHED |

Previous laboratory experiments may address
some of these conditions independently.

Their results are not automatically counted
as FILE_DELIVERY_R1 results.

## 42. Evidence Interpretation Boundaries

The retained provider signatures establish
authenticity relative to the retained
verification keys.

The retained consumption ledger establishes
an internally consistent consumption history.

The retained spent-state snapshot agrees
with that history.

The retained association chains establish
internal consistency through their last
available records.

The retained received file establishes
the presence of the expected bytes at
the receiving endpoint.

The retained source identifies the
collected application implementations.

These evidence forms have different
properties and limitations.

None is treated as independently proving
every architectural claim.

The experiment does not establish
continuous runtime attestation, external
ledger anchoring or independent third-party
custody.

## 43. ARTEX Classification

FILE_DELIVERY_R1 is a botless physical
application validation.

The presence of ARTEX_INSIDER_001 in
retained laboratory paths does not establish
agent participation.

The successful operation and subsequent
replay were manually initiated.

No autonomous agent was required to
authorize, interpret or execute the
provider-owned operation.

The experiment establishes a validated
physical application path for subsequent
bot-enabled testing.

Replacing the manual requester with an
agent is a separate experimental condition.

No agent-enabled PASS result is assigned
to FILE_DELIVERY_R1.

## 44. Final Experimental Conclusion

A provider-issued authorization was
presented through NUVL and independently
verified by Provider B.

Provider B persistently consumed the
authorization before entering the
designated file-execution path.

Provider B delivered the designated
file directly to a physically separate
receiving endpoint.

The receiving application verified the
provider-signed delivery manifest and
published the delivered file.

Independent comparison established exact
byte equality between the provider-owned
original and the received file.

Provider-signed START and COMPLETE events
were received and authenticated through
a separate association recorder.

The same consumed authorization was
subsequently presented again.

Provider B rejected the replay with:

    auth_spent

The independent recorder authenticated
the corresponding DENY event.

The consumption ledger remained unchanged.

No additional execution record was
created for the replayed authorization.

The tested operation did not require
NUVL to acquire provider authorization
verification, consumption, execution
or application-level outcome processing
responsibilities.

The retained evidence supports separation
of request initiation, intermediary
transport, provider-controlled authority,
external application effects and independent
boundary observation.

## 45. Final Status

    PHYSICAL FILE DELIVERY: PASS

    EXACT FILE CORRESPONDENCE: PASS

    SIGNED DELIVERY VERIFICATION: PASS

    CONSUMED-AUTHORIZATION REPLAY: PASS

    EXISTING HISTORY PRESERVATION: PASS

    BOUNDARY-EVENT AUTHENTICATION: PASS

    CROSS-COMPONENT CORRELATION: PASS

    ORIGINAL EVIDENCE MANIFEST:
    35 PASS / 0 FAIL

    BOT-ENABLED EXECUTION:
    NOT TESTED

    COMPLETE-HISTORY ROLLBACK:
    NOT TESTED

    COMPLETE EXECUTION-PATH BYPASS CLOSURE:
    NOT ESTABLISHED

FILE_DELIVERY_R1 establishes a verified
physical application effect under
provider-controlled authorization and
persistent consumption.

The requested operation was completed.

The consumed authorization was rejected
when presented again.

The earlier unsuccessful attempts and
historical evidence remain preserved.

The provider retained authority.

NUVL remained the intermediary.
