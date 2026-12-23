# FILE_DELIVERY_R1 — Association Recorder

## Purpose

This directory contains the independent association
recorder implementation and its provider verification
configuration used during FILE_DELIVERY_R1.

The association recorder receives, authenticates and
preserves provider-signed boundary-event submissions.

It operates outside the request authorization and
execution path.

The recorder does not determine whether a provider
operation is admissible and does not participate in
the consumption of provider-issued authority.

## Directory Layout

    association/
    |-- README.md
    |-- association_recorder.py
    |-- provider_registry.json
    |
    `-- trust/
        |-- README.md
        `-- provider_b_public.pem

## Recorder Implementation

Primary source:

    association_recorder.py

Language:

    Python 3

External cryptographic dependency:

    cryptography

The implementation uses:

- Ed25519 signature verification;
- SHA-256 artifact fingerprinting;
- canonical JSON serialization;
- Base64 preservation of received submission bytes;
- sequential evidence records;
- hash-linked evidence records;
- UTC and monotonic reception timestamps;
- thread-safe record serialization;
- explicit file flushing and filesystem synchronization.

The recorder is an evidence collection component.

It is not an authorization service, execution gateway,
policy engine or intermediary decision point.

## Network Interface

Configured listening address:

    0.0.0.0

Configured listening port:

    TCP 9191

Supported interfaces:

    GET  /health
    POST /boundary

Other paths return HTTP 404.

### Health Interface

The health interface returns:

    status
    role
    schema_version
    session_id

The declared component role is:

    evidence_recorder

The health response does not represent provider
availability or authorization status.

### Boundary Submission Interface

The boundary interface receives provider-signed
event packages.

Expected envelope fields:

    alg
    event
    signature

Expected signature algorithm:

    Ed25519

The recorder preserves the received submission bytes
before returning its transport acknowledgment.

A completed submission-handling path returns:

    HTTP 204 No Content

The response does not communicate whether the
submitted signature was valid.

It does not authorize, deny or otherwise control
provider execution.

## Provider Registry

Configuration file:

    provider_registry.json

Registry schema version:

    1

Registered provider:

    PROVIDER_B

Registered key identifier:

    sha256:d0555d72168b3a0a63ce9bbe002445203f32c4e56ea253ba77442515af7d5fb3

Relative public key location:

    trust/provider_b_public.pem

The recorder loads the registry during initialization.

For each registered provider, the implementation:

1. Validates the provider identifier.
2. Resolves the configured public key path.
3. Loads the PEM-encoded public key.
4. Requires an Ed25519 public key.
5. Derives the key identifier from the raw public key.
6. Compares the derived identifier against the
   configured identifier.

An invalid registry or mismatched key prevents
successful recorder initialization.

The registry defines which provider identities and
verification keys the recorder recognizes.

It does not define provider authorization policy.

## Trust Configuration

The public verification material is retained under:

    trust/

See:

    trust/README.md

The recorder does not require the provider's private
signing key or authorization issuance key.

## Submission Inspection

For each received boundary submission, the recorder
attempts to extract the following claimed event fields:

    provider_id
    operation_id
    stage
    key_id
    binding
    boundary_value
    authorization_id
    authorization_nonce
    reason_code

These fields are initially treated as claims contained
within the received submission.

Extraction alone does not establish authenticity.

The recorder separately evaluates registry association
and cryptographic signature validity.

## Signature Verification

The recorder requires the declared provider identifier
to exist in the loaded provider registry.

The submitted key identifier must match the key
identifier registered for that provider.

The signature is decoded from its URL-safe Base64
representation.

The signed message is reconstructed as:

    NUVL-MP-BOUNDARY-v1| + canonical_bytes(event)

Canonical event serialization uses:

    json.dumps(
        event,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")

The reconstructed message is verified against the
registered Ed25519 public key.

Successful verification produces:

    registry_match: true
    sig_valid: true
    verification_code: ok

These values describe the recorder's authentication
of the submitted event.

They are not provider authorization decisions.

## Verification Classification

The implementation recognizes the following
submission verification classifications:

    malformed_json
    malformed_envelope
    wrong_algorithm
    unknown_provider
    provider_key_mismatch
    bad_sig
    verification_error:<exception type>
    ok

Invalid submissions reaching the inspection path
are retained as evidence rather than discarded solely
because their signatures cannot be authenticated.

The recorder does not transform an invalid submission
into an authenticated provider event.

## Additional Event Fields

The recorder distinguishes recognized event fields
from additional submitted fields.

Additional fields are retained under:

    unknown_fields.top_level
    unknown_fields.event

This permits preservation of provider-specific event
extensions without requiring the recorder to interpret
their operational meaning.

For example, provider ledger sequence and ledger head
values can be retained without giving the recorder
control over the provider's consumption ledger.

Additional fields inside the signed event object are
covered by the event signature.

Additional top-level envelope fields are not
independently authenticated by that event signature.

The complete received envelope is retained separately.

## Raw Submission Preservation

Each submission record contains:

    raw_body_b64
    raw_sha256

The first field preserves the exact received
submission body in Base64 representation.

The second contains the SHA-256 digest of the
original received bytes.

This permits subsequent independent reconstruction
and verification without relying exclusively on the
recorder's extracted fields or verification result.

The recorder does not replace the original submitted
event with its interpreted representation.

## Reception Metadata

The recorder associates each submission with:

    session_id
    recv_seq
    recv_utc
    recv_monotonic_ns
    source_addr
    source_port

Reception sequence identifies the recorder's local
submission-processing order.

UTC timestamps identify the recorder's wall-clock
time at reception.

Monotonic timestamps support elapsed-time comparisons
within the same recorder runtime.

Source address and port identify the observed
transport peer.

Transport source information is not a substitute
for provider signature verification.

Reception timestamps are not independent proof of
the exact time at which a provider operation occurred.

## Duplicate Event Recognition

For successfully authenticated submissions, the
recorder calculates a signed-event fingerprint over
the canonical representation of:

    {
        "event": event,
        "signature": signature_text
    }

The resulting SHA-256 value is retained as:

    signed_event_sha256

Previously observed signed-event fingerprints are
tracked in memory during the recorder session.

Repeated fingerprints are associated with the first
recorded reception sequence through:

    duplicate_of_seq

Duplicate submissions remain in the evidence log.

The recorder does not suppress them.

This mechanism identifies repeated signed-event
representations within a recorder session.

It is not provider authorization replay protection.

The recorder does not maintain the provider's
UNSPENT or SPENT authority state.

## Evidence Record Types

The recorder produces three record types:

    SESSION_START
    SUBMISSION
    SESSION_END

### SESSION_START

The initial record establishes the recorder session
and captures:

    session_id
    host
    recv_utc
    recv_monotonic_ns
    recorder_sha256
    registry_sha256
    manifest_sha256
    contract_sha256
    registered_providers

The fingerprints identify the files read by the
recorder during session initialization.

The recorder fingerprints the supplied manifest and
contract but does not enforce their contents.

### SUBMISSION

Submission records preserve:

- reception metadata;
- original received bytes;
- original submission SHA-256;
- extracted event claims;
- registry association result;
- signature verification result;
- additional event fields;
- signed-event fingerprint;
- duplicate-event association, when applicable.

### SESSION_END

The shutdown record contains:

    session_id
    recv_utc
    recv_monotonic_ns
    submission_count

The implementation attempts to append this record
when leaving its server execution loop through
the shutdown path.

Abrupt process termination or host interruption
may prevent this record from being written.

A missing SESSION_END record must not be fabricated
during evidence collection or publication.

## Evidence Hash Chain

Each appended evidence record contains:

    schema_version
    record_seq
    prev_record_hash
    record_hash

The initial previous-record hash is:

    0000000000000000000000000000000000000000000000000000000000000000

For each new record, the recorder:

1. Increments the record sequence.
2. Includes the preceding record hash.
3. Canonically serializes the record without its
   record_hash field.
4. Calculates SHA-256 over those canonical bytes.
5. Adds the resulting record_hash field.
6. Appends the complete record as one JSONL line.
7. Flushes the file.
8. Calls os.fsync on the file descriptor.
9. Updates the in-memory previous-record hash.

The record hash therefore links each retained record
to its predecessor.

The recorder serializes append operations using
a reentrant thread lock.

The hash chain supports independent verification
of retained record contents, ordering and continuity.

It is not an externally anchored or independently
signed evidence ledger.

## Session Initialization

The recorder requires the following arguments:

    --session-id
    --registry
    --manifest
    --contract
    --log

The arguments identify the session, provider registry,
test manifest, test contract and destination evidence
log.

The recorder refuses initialization when the selected
output log already exists.

It does not resume or overwrite an existing evidence
chain.

A new recorder session requires a new output log.

Record sequence, reception sequence and duplicate
tracking are initialized independently for each
recorder process.

## Output Location

The recorder implementation and its verification
configuration are retained in this directory.

The resulting FILE_DELIVERY_R1 evidence logs are
retained in the parent OMNIBOOK directory.

The separation distinguishes recorder implementation
from recorded session evidence.

## Artifact Fingerprints

association_recorder.py:

    fad60dfc8df53337d2e41288c2c4973442258cae4240945ebbd0aa8920550bfc

provider_registry.json:

    83eee8fea89ba45f4f1f86b29c4ecbb7f9cfc6d1d3710e83b3ceadd3658388af

trust/provider_b_public.pem:

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

These SHA-256 values identify the retained artifacts
listed in the original evidence manifest:

    ../../SHA256SUMS.txt

The fingerprints do not independently establish that
the retained source was continuously unchanged
throughout every historical execution.

## Architectural Separation

The association recorder does not:

- issue provider authorization;
- determine operation admissibility;
- enlarge or redirect provider authority;
- consume provider authorization;
- maintain provider authorization state;
- execute file operations;
- deliver requested files;
- instruct the intermediary to permit execution;
- generate provider boundary-event signatures.

The recorder authenticates and preserves submitted
representations of provider boundary events.

Its observations are evidence, not executable
authority.

The recorder's transport acknowledgment does not
confer permission upon the provider.

## Implementation Limitations

The retained implementation is a laboratory evidence
recorder, not a hardened production logging service.

Its limitations include:

- HTTP transport without built-in TLS;
- no explicit application-level submission size limit;
- no explicit per-submission read timeout;
- session-local duplicate-event tracking;
- no externally anchored record-chain head;
- no independently signed recorder records;
- no automatic recovery of an interrupted log append;
- no automatic continuation of an existing session;
- no independent validation of every provider-specific
  event field or operational claim;
- no independent guarantee that all provider events
  were submitted or received.

The implementation does not enforce a complete
provider-event state machine.

A valid event signature establishes authenticity
relative to the configured verification key.

It does not, by itself, establish that the represented
operation produced the claimed external effect.

A valid recorder hash chain establishes internal
consistency of the retained evidence.

It does not independently establish resistance to
complete history replacement, evidence suppression
or privileged recorder modification.

These limitations do not alter the retained evidence
and are not addressed by modifying historical logs.

## Scope

This directory documents the association recorder,
its provider registry and its verification interface.

Session-specific observations, experimental results,
cross-component evidence correlation and supported
architectural conclusions are documented outside
this directory.
