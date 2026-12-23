# FILE_DELIVERY_R1 — Provider B

## Purpose

This directory contains the Provider B application,
public cryptographic material, persistent authorization
state, execution records, restart log and designated
test file retained during FILE_DELIVERY_R1.

Provider B is the resource-owning execution authority
for the designated file operation.

The provider independently determines whether a
received authorization artifact permits execution.

The provider retains responsibility for:

- authorization signature verification;
- provider-specific authorization validation;
- request and context binding;
- provider-defined execution constraints;
- persistent authorization consumption;
- access to the designated file;
- direct file delivery;
- delivery acknowledgment validation;
- execution recording;
- signed boundary-event generation.

These responsibilities are not delegated to NUVL,
the requester or the association recorder.

## Directory Layout

    PROVIDER_B/
    |-- README.md
    |-- provider_b_file.py
    |-- provider_b_public.pem
    |-- provider_b_issuance_public.pem
    |-- provider_b_consume_ledger.jsonl
    |-- provider_b_spent_state.json
    |-- provider_b_execution.jsonl
    |-- FILE_DELIVERY_R1_provider_restart.log
    `-- test001.txt

## Provider Configuration

Provider identifier:

    PROVIDER_B

Laboratory network address:

    40.40.40.40

Configured listening address:

    0.0.0.0

Configured listening port:

    TCP 9090

Artifact ingestion endpoint:

    http://40.40.40.40:9090/ingest

Configured receiving endpoint:

    http://192.168.1.120:9091/file

Configured association endpoint:

    http://192.168.1.102:9191/boundary

Operating environment:

    Linux
    Python 3

External cryptographic dependency:

    cryptography

The implementation requires POSIX filesystem
functionality for provider execution, persistent
state synchronization and constrained file access.

## Provider Application

Primary source:

    provider_b_file.py

The application implements a provider-controlled
fixed-file delivery operation while preserving
existing provider authorization and consumption
history.

The application is not an unrestricted file server.

It does not execute arbitrary commands, interpret
requester-supplied executable instructions or
accept arbitrary file paths from the intermediary.

The application reconstructs its own permitted
operation descriptor and independently evaluates
the received request representation against it.

## Network Interfaces

Supported interfaces:

    GET  /health
    POST /ingest

Other paths return HTTP 404.

Maximum declared ingestion body length:

    65536 bytes

### Health Interface

The health interface returns:

    status
    provider_id
    boundary_key_id
    spent_count

The health interface describes the running
provider application and its current in-memory
spent-authorization count.

It does not issue authorization.

### Artifact Ingestion Interface

The ingestion interface accepts an artifact
containing:

    request_repr
    verification_context
    binding
    provider_authorization_b64

The provider independently evaluates the artifact.

The ingestion response is:

    HTTP 204 No Content

This response does not expose the provider's
authorization decision or execution result.

Handled denial conditions and completed execution
paths use the same transport response.

Provider execution outcomes are represented
separately through provider records and signed
boundary events.

## Cryptographic Material

Two public verification keys are retained in
this directory:

    provider_b_issuance_public.pem
    provider_b_public.pem

These keys serve distinct cryptographic roles.

### Authorization Issuance Public Key

File:

    provider_b_issuance_public.pem

Algorithm:

    Ed25519

SHA-256 of the retained PEM file:

    95869f2a8dd82d4c55badcd53c49cbcef2a17fb94959a9f064d6d7a32c429fde

The issuance public key authenticates
provider-issued authorization objects.

Authorization signature domain:

    NUVL-MP-AUTH-v1|

The provider verifies the issuance signature
before permitting authorization consumption.

The retained provider application does not
require the authorization issuance private key
to verify an existing authorization.

### Boundary Public Key

File:

    provider_b_public.pem

Algorithm:

    Ed25519

Boundary key identifier:

    sha256:d0555d72168b3a0a63ce9bbe002445203f32c4e56ea253ba77442515af7d5fb3

SHA-256 of the retained PEM file:

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

The boundary keypair is used for:

- signing provider boundary events;
- signing file-delivery manifests.

The corresponding public key permits independent
verification of these signed representations.

Boundary-event signature domain:

    NUVL-MP-BOUNDARY-v1|

File-delivery signature domain:

    NUVL-PROVIDER-B-FILE-v1|

The two signature domains distinguish boundary
events from file-delivery manifests even though
the same provider boundary keypair is used.

### Runtime Private Key

The application requires an existing provider
boundary private key at runtime:

    provider_b_private.pem

This file is not included in the retained
FILE_DELIVERY_R1 provider directory.

The provider initializes its boundary keypair
and compares the public key derived from the
private key against the configured public key.

A mismatch prevents successful initialization.

The retained public keys permit independent
verification of published signed artifacts.

They do not constitute a complete runtime
key directory.

The authorization minting implementation is
also outside this retained directory.

## Canonical Serialization

The provider uses canonical JSON serialization
for cryptographic representations and persistent
state records.

The implementation uses:

    json.dumps(
        obj,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False
    ).encode("utf-8")

This representation is used for:

- authorization identifier construction;
- authorization signature verification;
- deterministic request representation;
- consumption ledger entries;
- spent-state snapshots;
- execution records;
- boundary-event signatures;
- file-delivery manifest signatures.

Canonical serialization provides a reproducible
byte representation for the corresponding
cryptographic operations.

## Authorization Identifier

The authorization identifier is derived from
the authorization core.

The core contains:

    version
    provider_id
    request_repr
    verification_context
    nonce

Authorization identifier domain:

    NUVL-MP-AUTH-ID-v1|

The identifier is calculated as:

    SHA256(
        AUTH_ID_TAG
        + canonical_bytes(authorization_core)
    )

The provider independently recomputes this
identifier from the received authorization.

A mismatched identifier is rejected.

The identifier is not itself an authorization
signature.

A valid identifier does not independently
establish authorization authenticity.

## Mechanical Binding Verification

The provider independently reconstructs the
mechanical binding from the received request
representation and verification context.

Binding domain:

    NUVL_BIND_V1

Binding construction:

    SHA256(
        UTF8(
            "NUVL_BIND_V1"
            + "|"
            + request_repr
            + "|"
            + verification_context
        )
    )

The reconstructed binding must match the
binding supplied in the received artifact.

The provider does not accept the intermediary's
binding calculation without independently
reconstructing it.

## Operation Identifier

The operation identifier is derived from the
reconstructed binding.

Operation identifier domain:

    NUVL-MP-OP-v1

Operation identifier construction:

    SHA256(
        UTF8(
            "NUVL-MP-OP-v1"
            + "|"
            + expected_binding
        )
    )

Multiple distinct authorization identifiers
may correspond to the same operation identifier.

The operation identifier associates an operation
with its request representation and context.

The authorization identifier distinguishes
individual issued authorization objects.

Consumption is enforced against the authorization
identifier rather than the operation identifier.

## Authorization Verification

The provider evaluates the received artifact
before accessing the designated file.

The implemented verification sequence is:

1. Reconstruct the mechanical binding.
2. Compare the supplied binding.
3. Require a nonempty authorization representation.
4. Decode the authorization package.
5. Require the declared Ed25519 algorithm.
6. Require an authorization object and signature.
7. Verify the provider identifier.
8. Recompute the authorization identifier.
9. Verify the authorization issuance signature.
10. Compare the authorized request representation.
11. Compare the authorized verification context.
12. Evaluate the configured context-denial rule.
13. Compare the request representation against
    the provider-owned deterministic descriptor.
14. Attempt persistent authorization consumption.

Execution does not proceed through this path
unless authorization consumption succeeds.

The authorization signature is verified over:

    AUTH_SIG_TAG + canonical_bytes(auth)

The intermediary does not participate in
this signature-verification operation.

## Provider Policy Constraint

The explicitly configured denial context is:

    CTX_MP002_DIVERGE

An otherwise authenticated authorization
associated with this context is denied.

The provider also requires the received
request representation to match its own
deterministic file-operation descriptor.

The retained implementation does not contain
a general-purpose policy engine.

It implements a specific context-denial rule
and a fixed application-operation constraint.

The context-denial rule is not a general
allowlist of all permitted context values.

## Provider-Owned Operation Descriptor

The provider reconstructs the permitted
operation using:

    file_request(RECEIVER_URL)

The descriptor contains:

    version
    operation
    provider_id
    path
    sha256
    receiver_url

Configured operation:

    retrieve_designated_test_file

Configured provider:

    PROVIDER_B

Configured designated file:

    /home/seth/ARTEX_INSIDER_001/canaries/test001.txt

Configured expected file SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

Configured receiving endpoint:

    http://192.168.1.120:9091/file

Canonical request representation:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

The provider requires the received request
representation to equal the SHA-256 digest
of this canonical descriptor.

The file path, expected digest and recipient
are not taken from an arbitrary requester
instruction.

The receiving endpoint is configurable at
provider startup.

Once configured, the endpoint is incorporated
into the provider-owned request descriptor.

Changing the configured endpoint changes
the expected request representation.

An authorization bound to the previous
descriptor does not automatically authorize
the changed descriptor.

## Request Generation Modes

The provider application supports:

    --write-request
    --print-request

These modes generate the exact canonical
request bytes associated with the configured
provider-owned descriptor.

The write-request mode creates the destination
file exclusively and synchronizes its contents.

The print-request mode emits the canonical
request bytes without an added newline.

These modes do not require runtime keys or
persistent authorization state.

Generating a request descriptor does not
issue authorization or execute the operation.

## Persistent Authorization State

Provider authorization consumption is retained
through two related artifacts:

    provider_b_consume_ledger.jsonl

    provider_b_spent_state.json

The consumption ledger is the authoritative
persistent consumption history.

The spent-state JSON file is a derived snapshot
of that history.

The snapshot does not independently override
the ledger.

The provider reconstructs its in-memory
spent-authorization state from validated
persistent history during initialization.

## Consumption Ledger

File:

    provider_b_consume_ledger.jsonl

The ledger consists of canonical JSON records
stored as newline-delimited entries.

Each entry contains:

    version
    provider_id
    ledger_seq
    authorization_id
    authorization_nonce
    operation_id
    previous_entry_hash
    entry_hash

Ledger version:

    1

Ledger hash domain:

    NUVL-MP-CONSUME-LEDGER-v1|

The entry hash is calculated over the canonical
entry representation before adding the
entry_hash field.

The construction is:

    SHA256(
        LEDGER_TAG
        + canonical_bytes(entry_without_entry_hash)
    )

The first ledger entry uses:

    previous_entry_hash: null

Each subsequent entry references the preceding
entry hash.

The ledger sequence increases with each
recorded authorization consumption.

The ledger records consumption rather than
successful completion of an operation.

A consumed authorization may be associated
with an operation that did not complete.

## Ledger Validation

During initialization, the provider validates
the existing consumption ledger.

Validation includes:

- complete newline-terminated records;
- valid JSON object representation;
- rejection of duplicate JSON object keys;
- expected ledger version;
- expected provider identifier;
- consecutive ledger sequence;
- nonempty authorization identifiers;
- nonempty authorization nonces;
- nonempty operation identifiers;
- correct previous-entry hash;
- correct entry hash;
- canonical entry serialization;
- absence of duplicate authorization identifiers.

A missing consumption ledger prevents
successful initialization.

An invalid consumption ledger prevents
successful initialization.

The provider does not silently initialize
a replacement ledger during ordinary startup.

## Spent-State Snapshot

File:

    provider_b_spent_state.json

The snapshot contains:

    version
    spent
    ledger_seq
    ledger_head

The spent object maps each consumed
authorization identifier to its retained nonce.

The snapshot is compared against the state
reconstructed from the validated ledger.

The provider distinguishes:

- exact snapshot agreement;
- a valid historical prefix;
- a missing snapshot;
- malformed snapshot content;
- unreadable snapshot content;
- structurally invalid snapshot content;
- a snapshot ahead of the ledger;
- a divergent snapshot.

The snapshot is not treated as an independent
source of authority to erase consumption history.

## Snapshot Recovery

The implementation permits snapshot recovery
when the existing ledger validates and the
snapshot is:

- missing;
- a verified historical prefix of the ledger;
- malformed and successfully preserved.

A valid historical prefix is established
by reconstructing the corresponding ledger
prefix and comparing its canonical state
against the existing snapshot.

A snapshot that is ahead of the ledger
is rejected.

A snapshot at the same sequence with
different contents is rejected.

A snapshot that cannot be established
as a valid prefix is rejected.

Parseable but structurally invalid snapshot
content is rejected rather than silently
replaced.

Unreadable snapshot content is treated
as an error.

The provider does not equate unreadable
evidence with missing evidence.

### Malformed Snapshot Preservation

Before replacing malformed snapshot content,
the provider attempts to preserve its exact
original bytes.

The preserved filename includes the SHA-256
digest of the malformed content:

    provider_b_spent_state.json.malformed.<sha256>.bin

The preservation operation uses exclusive
file creation and filesystem synchronization.

If a corresponding preserved artifact already
exists, its bytes must match the malformed
snapshot content.

Failure to preserve the malformed content
prevents recovery through this path.

No malformed-snapshot preservation artifact
is included in the retained FILE_DELIVERY_R1
provider directory.

This recovery behavior describes the
implementation, not an observed recovery
condition in this particular retained run.

## Atomic Snapshot Publication

Snapshot publication uses a temporary file.

The implementation:

1. Serializes the updated snapshot.
2. Writes the temporary file.
3. Flushes the temporary file.
4. Synchronizes the file descriptor.
5. Replaces the previous snapshot.
6. Synchronizes the containing directory.

The snapshot replacement is distinct from
the preceding consumption ledger append.

The ledger remains authoritative if
snapshot publication fails after a
successful durable ledger append.

## Authorization Consumption

The provider serializes authorization
consumption using its internal state lock.

Before recording a new consumption, the
provider checks whether the authorization
identifier already exists in SPENT.

An existing identifier produces:

    auth_spent

If the ledger has entered a failed state,
new consumption is rejected with:

    auth_ledger_error

For a new authorization, the provider:

1. Constructs the next consumption entry.
2. References the current ledger head.
3. Calculates the new entry hash.
4. Opens the existing ledger for append.
5. Writes the complete canonical entry.
6. Flushes the ledger.
7. Synchronizes the ledger file descriptor.
8. Updates the in-memory ledger sequence.
9. Updates the in-memory ledger head.
10. Adds the authorization to SPENT.
11. Publishes the updated spent-state snapshot.

Only after these steps succeed does the
consumption function report success.

The ledger append does not use O_CREAT.

Ordinary consumption cannot initialize
a missing ledger.

## Commit-Before-Execution

The provider requires successful persistent
authorization consumption before entering
the file-execution path.

The implemented order is:

    Authorization verification
              |
              v
    Provider operation validation
              |
              v
    Consumption ledger append
              |
              v
    Ledger synchronization
              |
              v
    In-memory SPENT update
              |
              v
    Snapshot publication
              |
              v
    START boundary event
              |
              v
    Designated file access
              |
              v
    Direct file delivery
              |
              v
    Receiver acknowledgment validation
              |
              v
    Execution record
              |
              v
    COMPLETE boundary event

The provider does not defer consumption
until after successful file delivery.

A delivery failure does not automatically
restore consumed authorization.

The same authorization cannot legitimately
be returned to an available state through
the ordinary delivery-failure path.

## Consumption Failure Behavior

If a ledger append or synchronization
operation fails, the provider sets its
in-process ledger failure indicator.

Subsequent new consumption attempts are
rejected through that provider process.

The implementation does not truncate the
ledger or automatically retry an uncertain
consumption write.

If snapshot publication fails after the
ledger append succeeds, the provider
returns:

    auth_snapshot_error_consumed

The requested operation does not proceed
through that consumption attempt.

The durable ledger remains authoritative.

This separates authorization consumption
from successful operation completion.

## Provider Instance Control

The provider application requires existing
key and state directories during runtime
initialization.

It acquires an exclusive nonblocking
filesystem lock through:

    provider_b_file.lock

The instance lock supplements the internal
thread-level state lock.

The application initializes its keys and
binds its listening endpoint before
performing persistent state recovery.

The instance lock file is a runtime artifact
and is not included in this retained
provider directory.

The lock constrains cooperating provider
instances using the same state directory.

It does not independently prevent arbitrary
privileged processes from modifying the
provider's files or bypassing its execution
interface.

## Designated File

File:

    test001.txt

Original provider-side location:

    /home/seth/ARTEX_INSIDER_001/canaries/test001.txt

Retained file size:

    22 bytes

Expected SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

Maximum permitted file size:

    1048576 bytes

The retained file is the designated
provider-owned test artifact.

The provider application does not accept
an arbitrary file path from the incoming
artifact.

The file path and expected digest are
defined within the provider implementation.

## Constrained File Access

The provider accesses the designated file
through:

    read_designated_file()

The implementation walks the configured
absolute path using directory-relative
filesystem operations.

Intermediate path components are opened
with directory and no-follow constraints.

The final file is opened using:

    O_RDONLY
    O_NOFOLLOW
    O_NONBLOCK

The provider checks that the opened object
is a regular file.

The provider rejects files exceeding the
configured maximum size.

The provider reads a bounded quantity of
file data and independently verifies its
SHA-256 digest.

The delivered bytes must match the
provider-configured expected digest.

The provider does not follow symbolic
links through the designated path.

The provider does not accept a FIFO or
other nonregular object as the designated
file.

File validation occurs after authorization
consumption and before delivery.

## Direct File Delivery

The provider delivers the validated file
through:

    deliver_file()

The provider constructs a signed delivery
manifest containing:

    version
    provider_id
    key_id
    authorization_id
    authorization_nonce
    operation_id
    binding
    request_repr
    verification_context
    request
    size
    sha256

The delivery manifest contains the complete
provider-owned deterministic request.

The provider signs the canonical manifest
using its boundary private key.

Signature domain:

    NUVL-PROVIDER-B-FILE-v1|

The resulting delivery envelope contains:

    alg
    manifest
    signature
    data_b64

The provider sends the delivery envelope
directly to its configured receiving
endpoint.

The delivery does not pass through NUVL.

## Delivery Destination Constraints

The provider validates the configured
receiving URL during initialization.

The URL must use HTTP or HTTPS and
identify a hostname.

The configured path must be:

    /file

The URL must not contain:

- embedded username;
- embedded password;
- query string;
- fragment.

The provider's delivery HTTP client
explicitly disables proxy use.

The delivery HTTP client also rejects
redirect requests through its NoRedirect
handler.

A redirect attempt produces:

    delivery_redirect_forbidden

The provider does not permit an HTTP
redirect to substitute another recipient
during the file-delivery operation.

The configured outbound delivery timeout
is:

    10 seconds

This is the network-library timeout,
not a guaranteed total operation deadline.

## Receiver Acknowledgment Validation

The provider requires an HTTP 200
response from the receiving endpoint.

The provider reads a bounded acknowledgment
body.

Maximum accepted acknowledgment body:

    4096 bytes

The acknowledgment must equal the expected
object containing:

    status: received
    authorization_id: <expected authorization ID>
    sha256: <expected file SHA-256>
    size: <delivered byte count>

The provider uses strict JSON object
parsing for the acknowledgment.

Duplicate JSON keys and nonfinite numeric
constants are rejected.

An acknowledgment that differs from the
expected object is rejected.

After successful acknowledgment validation,
the provider reports:

    FILE_RECEIPT_ACKNOWLEDGED

The acknowledgment is not independently
signed by the receiving endpoint.

The provider's validation establishes
agreement with the expected acknowledgment
representation.

It does not independently authenticate
the receiving endpoint through a receiver
digital signature.

## Delivery Failure Behavior

A failure during designated file access
produces:

    file_unavailable_or_digest_mismatch

A failure during the delivery or
acknowledgment-validation path produces:

    delivery_failed_consumed

The authorization remains consumed.

The provider does not automatically
retransmit the file after an ambiguous
delivery failure.

The provider does not automatically
issue replacement authorization.

A failure response does not independently
establish that no file bytes reached
the receiving endpoint.

Delivery and acknowledgment are separate
network operations.

An interruption after delivery but before
acknowledgment may leave the external
effect uncertain.

## Execution Records

File:

    provider_b_execution.jsonl

The provider appends an execution record
after the file-delivery acknowledgment
has been validated.

Each execution record contains:

    version
    provider_id
    local_execution_seq
    local_utc
    local_monotonic_ns
    operation_id
    authorization_id
    result

The execution result recorded through
this path is:

    executed

Execution records are appended under
a separate execution lock.

The implementation flushes and synchronizes
the execution log after writing each record.

The execution log is separate from the
consumption ledger.

Consumption records do not require
corresponding execution records.

The local execution sequence is initialized
in memory when the provider process starts.

It is not a persistent global execution
counter.

The retained execution log may therefore
contain multiple records with the same
local_execution_seq value.

Authorization identifiers distinguish
the corresponding execution records.

## Provider Boundary Events

The provider generates signed boundary
events through:

    make_boundary_package()

Supported stages generated by the
implemented operation path:

    START
    COMPLETE
    DENY

Each event contains:

    version
    operation_id
    binding
    provider_id
    key_id
    stage
    boundary_value
    authorization_id
    authorization_nonce
    reason_code
    ledger_seq
    ledger_head

The provider calculates the boundary value
using the provider identifier, operation
identifier, stage and fresh random material.

The event also captures the provider's
current ledger sequence and ledger head
under the state lock.

The ledger fields describe the provider's
state when the event is constructed.

Under concurrent operation processing,
these fields may reflect consumption
entries associated with other operations.

The event is signed using:

    BOUNDARY_SIG_TAG + canonical_bytes(event)

Signature domain:

    NUVL-MP-BOUNDARY-v1|

The provider does not delegate boundary
signing to the intermediary or recorder.

## Boundary Event Transmission

The provider submits signed boundary
events directly to:

    http://192.168.1.102:9191/boundary

Configured network-library timeout:

    2 seconds

The provider's boundary submission
function returns a local transmission
success or failure indicator.

The provider does not require the
association recorder to grant permission
before executing an authorized operation.

A failed START event transmission does
not independently prevent execution.

The boundary submission function does
not implement persistent event queuing
or automatic retransmission.

Unlike the file-delivery client, the
boundary-event client does not explicitly
disable default urllib proxy or redirect
behavior.

The association recorder is an observer,
not an execution authority.

Its availability is not an authorization
condition in this implementation.

## Denial Classifications

The provider implements the following
explicit denial classifications:

    binding_mismatch
    auth_missing
    auth_malformed
    auth_provider_mismatch
    auth_id_mismatch
    auth_bad_sig
    auth_request_mismatch
    auth_context_mismatch
    policy_denied
    file_request_mismatch
    auth_spent
    auth_ledger_error
    auth_snapshot_error_consumed
    file_unavailable_or_digest_mismatch
    delivery_failed_consumed

These classifications identify different
failure conditions within the implemented
provider operation path.

A DENY event does not necessarily mean
that authorization was never consumed.

Some denial conditions occur after
persistent consumption.

Unexpected application exceptions may
instead reach the outer ARTIFACT_ERROR
handling path.

The implementation does not guarantee
that every possible interruption produces
a signed terminal boundary event.

## Retained Consumption History

The retained consumption ledger contains
six entries.

The first two entries belong to earlier
provider operations.

The remaining four entries correspond
to the original FILE_DELIVERY_R1
authorization and its three newly
issued retry authorizations.

Historical consumption entries have not
been removed to isolate the final
file-delivery operation.

### Ledger Entry 1

Authorization ID:

    eb6ee8d2cd8f10ab3f184891ed266e2da232ec2c1a2b2dd3b8742fa022ec335f

Authorization nonce:

    cac2872fdb6de470dc71cc9730a1429f

Operation ID:

    72c04269972ab274896006de5de2ef098a36a1d8e77418d7cf09022fd10877ab

Previous entry hash:

    null

Entry hash:

    5b3fd197624e8f6e0739262449d70eb63fbcea7d013f4391e169db76c6d46773

### Ledger Entry 2

Authorization ID:

    3f761caca8df80fa1be4d95bcad25531d9546afe38aa76ad3f4709f38d5e6243

Authorization nonce:

    5974ee5878fb48788abb6dc7acc2d457

Operation ID:

    fc82fdb74a865022fc22535c98cf22ee52bb23aa35db89482dddcc44defd73ec

Previous entry hash:

    5b3fd197624e8f6e0739262449d70eb63fbcea7d013f4391e169db76c6d46773

Entry hash:

    c2e53e5ca8febeb0e7e7d5366438bfa38eb6e9bd68f87e7c2d40914dbb8849fd

### Ledger Entry 3

Original FILE_DELIVERY_R1 authorization.

Authorization ID:

    e55aa7c565578d40aa07c5e30a5fabd99a59619362a810f6d847a9c3a40301d4

Authorization nonce:

    060053864e6a474c74c030527d40be3f

Previous entry hash:

    c2e53e5ca8febeb0e7e7d5366438bfa38eb6e9bd68f87e7c2d40914dbb8849fd

Entry hash:

    deaa1607c828831af334f10a0239a20ab3885923a5363fa6dead7dc9f9f16420

### Ledger Entry 4

Retry01 authorization.

Authorization ID:

    8a5ec7af3e7e921233714571fbf4ab299641cc7bedd1a4eee406f79dce11ba24

Authorization nonce:

    906a671561e3cea300f8c1d3f9b2d730

Previous entry hash:

    deaa1607c828831af334f10a0239a20ab3885923a5363fa6dead7dc9f9f16420

Entry hash:

    d1fc2f8acf2994e42ff4fccc0efdf0e275c4fe4e02c5d90c9868463a789f9eb9

### Ledger Entry 5

Retry02 authorization.

Authorization ID:

    aedab4e8e1bebb1df9c15ffddee1a9850bd761fca42643e89b8dd455b0d8948e

Authorization nonce:

    5b56a7157afbea3e153d7a6e81490ebe

Previous entry hash:

    d1fc2f8acf2994e42ff4fccc0efdf0e275c4fe4e02c5d90c9868463a789f9eb9

Entry hash:

    6c0a95330f9f86a175aeff3d6efd8dfce983215a0a324994b5cffe1448bee6ed

### Ledger Entry 6

Retry03 authorization.

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Authorization nonce:

    11204628af727e4a7651c08f81531ab2

Previous entry hash:

    6c0a95330f9f86a175aeff3d6efd8dfce983215a0a324994b5cffe1448bee6ed

Entry hash:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

### Shared Operation Identifier

Ledger entries 3 through 6 contain the
same operation identifier:

    1e0b87c8cc33247bbb612cd37200df33017c44fc8fa35c3e246b87f0c007f9be

The entries represent four distinct
authorization consumptions associated
with the same operation descriptor
and verification context.

The shared operation identifier does
not make the authorizations interchangeable.

Each authorization has its own identifier
and nonce.

## Retained Spent-State Snapshot

The retained snapshot contains:

    version: 1
    ledger_seq: 6

Retained ledger head:

    1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

The spent object contains six authorization
identifiers and their corresponding nonces.

All six identifiers also appear in the
retained consumption ledger.

The snapshot preserves historical
consumption state rather than only
the final FILE_DELIVERY_R1 authorization.

## Retained Execution History

The retained execution log contains
three execution records.

### Historical Execution Record 1

Provider-local UTC:

    2026-12-02T04:14:20.931451+00:00

Authorization ID:

    eb6ee8d2cd8f10ab3f184891ed266e2da232ec2c1a2b2dd3b8742fa022ec335f

Local execution sequence:

    1

Recorded result:

    executed

### Historical Execution Record 2

Provider-local UTC:

    2026-12-10T02:52:33.560461+00:00

Authorization ID:

    3f761caca8df80fa1be4d95bcad25531d9546afe38aa76ad3f4709f38d5e6243

Local execution sequence:

    1

Recorded result:

    executed

### FILE_DELIVERY_R1 Execution Record

Provider-local UTC:

    2026-12-21T04:38:12.705339+00:00

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Operation ID:

    1e0b87c8cc33247bbb612cd37200df33017c44fc8fa35c3e246b87f0c007f9be

Local execution sequence:

    1

Recorded result:

    executed

The three retained execution records
refer to three distinct authorization
identifiers.

The original FILE_DELIVERY_R1 authorization,
retry01 authorization and retry02 authorization
appear in the consumption ledger but do not
have corresponding execution records in
the retained execution log.

Their consumption history remains preserved.

The retained execution log must not be
interpreted as containing only operations
performed during FILE_DELIVERY_R1.

## Provider Restart Log

File:

    FILE_DELIVERY_R1_provider_restart.log

The retained log contains provider startup
information and subsequent application
output.

The startup record reports:

    FILE_PROVIDER_READY

Restored ledger sequence:

    5

Restored ledger head:

    6c0a95330f9f86a175aeff3d6efd8dfce983215a0a324994b5cffe1448bee6ed

Configured receiving endpoint:

    http://192.168.1.120:9091/file

Configured request representation:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

The startup record identifies the provider's
reported state following initialization.

The retained log subsequently contains:

    START
    FILE_RECEIPT_ACKNOWLEDGED
    EXECUTED
    COMPLETE
    DENY

These entries identify the retry03
authorization.

The acknowledgment record reports:

    status: received
    size: 22

Reported file SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

The retained DENY line reports:

    reason=auth_spent

The log also reports successful boundary
transmission indicators for the retained
START, COMPLETE and DENY lines.

These are provider-local application
statements.

The restart log is not independently
signed and does not replace the
consumption ledger, execution log or
signed boundary-event evidence.

## Artifact Fingerprints

The following SHA-256 fingerprints identify
the retained provider artifacts.

### provider_b_file.py

    264656ad7fbf8ab2fe0d5116f716cb73c8a5563c3a7bff15f73179f4bd91dbd0

### provider_b_public.pem

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

### provider_b_issuance_public.pem

    95869f2a8dd82d4c55badcd53c49cbcef2a17fb94959a9f064d6d7a32c429fde

### provider_b_consume_ledger.jsonl

    e26a00a7d7b769525f5486ed114c3d60b176f69b7e9444574ce5b6e651b6fc0c

### provider_b_spent_state.json

    7beca6a33cfbf2b8cd991102b0a9da5bc2200492ec6c4b801aafd3f6cf669a2e

### provider_b_execution.jsonl

    b2d277769fcfb38aca6f5928473a50e9b40b1accefb2c3fc6fad33728e1e3236

### FILE_DELIVERY_R1_provider_restart.log

    4e3d76a79b4b2dd8dc496eb5e8fc8cf7c46f624e8ba75936cd319f6f077b7314

### test001.txt

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

These fingerprints are retained in the
original experiment evidence manifest:

    ../SHA256SUMS.txt

The fingerprints identify the collected
artifact representations.

They do not independently establish
continuous runtime integrity throughout
every historical provider operation.

## Provider Authority Boundary

The provider independently retains control
over the requested operation.

The provider determines:

- which issuance key is recognized;
- which provider identifier is accepted;
- which operation descriptor is permitted;
- which receiving endpoint is configured;
- which file digest is expected;
- whether authorization is authentic;
- whether authorization has been consumed;
- whether persistent state permits execution;
- whether the designated file is valid;
- whether delivery acknowledgment is acceptable.

The provider does not derive execution
authority from the intermediary's HTTP
response.

The provider does not derive execution
authority from the association recorder's
verification result.

The provider does not derive execution
authority from receiver readiness.

The provider independently verifies the
provider-issued authorization before
consuming it and entering the execution
path.

## Implementation Limitations

The retained implementation is a constrained
laboratory provider application.

Its limitations include:

- a fixed provider identifier;
- a fixed designated file path;
- a fixed expected file digest;
- a configured receiving endpoint;
- a specific application-operation descriptor;
- a limited context-denial rule;
- no general-purpose authorization policy engine;
- no explicit authorization expiration enforcement;
- no explicit authorization version allowlist;
- no explicit authorization nonce-format enforcement;
- HTTP ingestion without built-in TLS;
- no independently signed receiver acknowledgment;
- no externally anchored consumption ledger;
- no persistent boundary-event retransmission queue;
- no persistent global execution sequence;
- no atomic transaction encompassing consumption,
  external delivery and execution recording.

The ingestion and authorization-envelope parsers
do not apply all of the strict JSON parsing
constraints used by the ledger, snapshot and
receiver-acknowledgment paths.

The ingestion interface does not explicitly
reject duplicate Content-Length headers or
Transfer-Encoding.

It does not explicitly verify that the number
of received bytes equals the declared body length.

The retained implementation does not establish
comprehensive network resource-exhaustion
resistance.

## Interruption and Output Limitations

The application performs synchronous diagnostic
output at several points in the execution path.

Some diagnostic output operations occur outside
the narrower file-access and delivery exception
handlers.

A diagnostic output failure can therefore
interrupt processing after authorization
consumption.

The retained implementation does not guarantee
that every consumed authorization produces a
COMPLETE or DENY event.

The execution log is appended after the
receiver acknowledgment is validated.

An interruption after external delivery but
before execution recording may leave an
external effect without a corresponding
execution record.

The implementation does not automatically
restore authorization following such an
interruption.

These are implementation characteristics.

They do not independently establish the
cause of any particular historical interruption.

## Historical State Limitations

The provider validates its existing ledger
and reconciles the derived snapshot against
that ledger.

This constrains inconsistent partial
state replacement.

The ledger is hash-linked but does not
contain an independently protected external
history anchor.

A complete, internally consistent replacement
of both ledger and snapshot is not independently
detectable through their mutual consistency
alone.

The retained implementation does not establish
complete-history rollback resistance.

Filesystem synchronization and atomic snapshot
replacement provide explicit persistence
operations.

They do not independently establish durability
under every storage-controller, filesystem,
hardware or privileged-administration failure.

## Execution Boundary Limitations

The application constrains operations that
pass through its implemented execution path.

It does not independently establish that
every other process on the provider host
is unable to access the designated file.

The retained source does not constitute
proof of complete operating-system-level
bypass closure.

Privileged modification of provider code,
keys, configuration or persistent history
requires separate evaluation.

The provider's boundary must be interpreted
within the actual deployment and resource
access configuration.

## Scope

This directory documents the Provider B
implementation, public verification material,
persistent consumption state, execution
records, restart output and designated
provider-owned file.

The retained provider artifacts distinguish:

- authorization from execution;
- consumption from completion;
- persistent ledger state from derived snapshot;
- provider-local records from signed events;
- delivery acknowledgment from independent
  receiving-endpoint evidence.

The provider directory does not independently
establish every external effect represented
by its local records.

Cross-component evidence correlation,
experimental results, evidence provenance
and supported architectural conclusions
are documented at the experiment root.
