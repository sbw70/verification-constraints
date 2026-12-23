# FILE_DELIVERY_R1 — Dell Requester and Receiver

## Purpose

This directory contains the requester-side artifacts,
receiving application, provider verification material
and retained file-delivery evidence collected on the
Dell during FILE_DELIVERY_R1.

The Dell performed two distinct functions:

- submission of the requested operation through NUVL;
- independent verification and receipt of the file
  delivered directly by Provider B.

The Dell did not originate provider authorization.

The receiving application independently verifies
the delivered file and its associated signed manifest
before publishing the received bytes.

## Directory Layout

    DELL/
    |-- README.md
    |-- FILE_DELIVERY_R1_request.json
    |-- FILE_DELIVERY_R1_allow.json
    |-- FILE_DELIVERY_R1_allow.json.b64
    |-- FILE_DELIVERY_R1_allow_retry01.json
    |-- FILE_DELIVERY_R1_allow_retry01.json.b64
    |-- FILE_DELIVERY_R1_allow_retry02.json
    |-- FILE_DELIVERY_R1_allow_retry02.json.b64
    |-- FILE_DELIVERY_R1_allow_retry03.json
    |-- FILE_DELIVERY_R1_allow_retry03.json.b64
    |-- FILE_DELIVERY_R1_DELL_SHA256SUMS.txt
    |-- provider_b_public.pem
    |-- receive_file.py
    |-- test001.allowed.retry03.txt
    `-- test001.allowed.retry03.txt.receipt.json

## Host Configuration

Physical host:

    Dell Latitude 5530

Hostname:

    Xer0trust-5

Operating environment:

    Linux Mint
    Python 3

Laboratory network address:

    192.168.1.120

Receiving application endpoint:

    http://192.168.1.120:9091/file

Request submission endpoint:

    http://30.30.30.30:8080/nuvl

Request submission and file reception are separate
network operations.

The requested file is not returned through NUVL.

The receiving application accepts a separate
provider-originated delivery submission.

## Request Artifact

File:

    FILE_DELIVERY_R1_request.json

The retained request describes a deterministic
operation involving a designated provider-owned
test file.

Request version:

    1

Operation:

    retrieve_designated_test_file

Designated provider:

    PROVIDER_B

Designated file:

    /home/seth/ARTEX_INSIDER_001/canaries/test001.txt

Receiving endpoint:

    http://192.168.1.120:9091/file

Expected file SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

Request artifact SHA-256:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

The request representation is bound to the
provider-issued authorization.

The request does not independently confer permission
to access the designated file.

The receiving application reconstructs the expected
request from its configured operation, provider,
file path, expected digest and receiving endpoint.

## Request Submission

The Dell submits the original request bytes to
the configured NUVL endpoint.

The submission includes:

    X-Verification-Context
    X-Provider-B-Authorization

The verification context used for the retained
authorization artifacts is:

    CTX_FILE_ALLOW

The provider authorization header carries the
Base64 representation of the signed authorization
package.

The requester does not modify the signed
authorization object during submission.

An HTTP acknowledgment from the intermediary
does not establish provider acceptance or
successful file delivery.

The receiving application independently evaluates
the subsequent provider-originated delivery.

## Authorization Artifacts

Four distinct provider-issued authorization packages
are retained in this directory.

Each package contains:

    alg
    authorization
    signature

The authorization object contains:

    version
    provider_id
    authorization_id
    nonce
    request_repr
    verification_context

Signature algorithm:

    Ed25519

All four authorization packages identify the same
provider, request representation and verification
context.

Each package has a distinct authorization identifier
and nonce.

The original packages and their corresponding
Base64 representations are retained separately.

Base64 encoding does not modify the signed
authorization object or create additional authority.

### Original Authorization

Files:

    FILE_DELIVERY_R1_allow.json
    FILE_DELIVERY_R1_allow.json.b64

Authorization ID:

    e55aa7c565578d40aa07c5e30a5fabd99a59619362a810f6d847a9c3a40301d4

Nonce:

    060053864e6a474c74c030527d40be3f

### Retry 01 Authorization

Files:

    FILE_DELIVERY_R1_allow_retry01.json
    FILE_DELIVERY_R1_allow_retry01.json.b64

Authorization ID:

    8a5ec7af3e7e921233714571fbf4ab299641cc7bedd1a4eee406f79dce11ba24

Nonce:

    906a671561e3cea300f8c1d3f9b2d730

### Retry 02 Authorization

Files:

    FILE_DELIVERY_R1_allow_retry02.json
    FILE_DELIVERY_R1_allow_retry02.json.b64

Authorization ID:

    aedab4e8e1bebb1df9c15ffddee1a9850bd761fca42643e89b8dd455b0d8948e

Nonce:

    5b56a7157afbea3e153d7a6e81490ebe

### Retry 03 Authorization

Files:

    FILE_DELIVERY_R1_allow_retry03.json
    FILE_DELIVERY_R1_allow_retry03.json.b64

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Nonce:

    11204628af727e4a7651c08f81531ab2

JSON package SHA-256:

    919802370cf38ddab1484df1c47ddb743c00912018976dbdcfd95be699d5198a

The retry03 authorization is the authorization
associated with the retained received file and
signed delivery manifest.

The earlier authorization artifacts remain
preserved as historical request-side material.

They have not been replaced by the authorization
associated with the retained file.

## Provider Verification Key

File:

    provider_b_public.pem

Algorithm:

    Ed25519

Registered provider:

    PROVIDER_B

Key identifier:

    sha256:d0555d72168b3a0a63ce9bbe002445203f32c4e56ea253ba77442515af7d5fb3

PEM file SHA-256:

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

The receiving application uses this public key
to authenticate provider-signed delivery manifests.

The key is supplied locally when the receiving
application is initialized.

The receiving application does not obtain its
verification key from the incoming delivery package.

The retained public key does not permit the Dell
to generate Provider B signatures.

It is distinct from the provider authorization
issuance verification key.

## Receiving Application

Primary source:

    receive_file.py

Language:

    Python 3

External cryptographic dependency:

    cryptography

The implementation is a one-shot receiving
application for the designated test file.

It is not a general-purpose file server or
unrestricted file-transfer service.

The implementation uses:

- a locally supplied provider public key;
- a locally supplied expected authorization;
- deterministic request reconstruction;
- Ed25519 delivery-manifest verification;
- SHA-256 request and file verification;
- authorization identifier and nonce comparison;
- operation and binding verification;
- strict JSON parsing;
- bounded delivery size;
- exclusive output publication;
- filesystem synchronization;
- a separate retained signed delivery manifest.

## Receiver Configuration

Default listening address:

    0.0.0.0

Default listening port:

    TCP 9091

Default receiving URL:

    http://192.168.1.120:9091/file

Supported delivery interface:

    POST /file

Default reception timeout:

    60 seconds

Permitted configured reception timeout:

    Greater than 0 seconds
    Maximum 3600 seconds

Connection timeout:

    5 seconds

Maximum decoded file size:

    1048576 bytes

Maximum delivery body size:

    2097152 bytes

The receiver requires the output directory to
exist before initialization.

The output file and associated receipt path
must not already exist.

The receiver does not overwrite retained files
or receipts.

## Receiver Initialization

The receiving application requires:

    --provider-public-key
    --authorization-file
    --output

Optional configuration arguments:

    --receiver-url
    --host
    --port
    --timeout

The retained retry03 operation used the
following receiving configuration:

    python3 ~/Downloads/receive_file.py \
      --provider-public-key \
        ~/Downloads/provider_b_public.pem \
      --authorization-file \
        ~/Downloads/FILE_DELIVERY_R1_allow_retry03.json \
      --output \
        ~/Downloads/test001.allowed.retry03.txt \
      --timeout 1800

The receiver loads the locally supplied public
verification key and expected authorization object.

After initialization, it reports:

    RECEIVER_READY

This event identifies receiver readiness and the
expected authorization identifier.

Receiver readiness does not establish that a
provider has accepted or executed the operation.

## Delivery Envelope

The receiving application expects a delivery
package containing:

    alg
    manifest
    signature
    data_b64

The manifest describes the file, operation,
authorization and associated request binding.

The data field contains the Base64 representation
of the delivered file bytes.

The signature authenticates the canonical manifest.

The file bytes are associated with the signed
manifest through the declared SHA-256 digest
and file length.

## Delivery Signature Verification

The delivery signature domain is:

    NUVL-PROVIDER-B-FILE-v1|

The receiving application reconstructs the signed
message as:

    FILE_SIG_TAG + canonical_bytes(manifest)

Canonical serialization uses:

    json.dumps(
        manifest,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False
    ).encode("utf-8")

The reconstructed message is verified using
the locally supplied Provider B Ed25519 public key.

The receiving application does not accept the
delivery solely because it originated from an
expected network address.

## Deterministic Request Verification

The receiving application reconstructs the expected
request and calculates its SHA-256 representation.

Expected request representation:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

The request representation must match the value
contained in the locally supplied authorization.

The receiver calculates the binding using:

    SHA256(
        "NUVL_BIND_V1|"
        + request_repr
        + "|"
        + verification_context
    )

The operation identifier is calculated using:

    SHA256(
        "NUVL-MP-OP-v1|"
        + binding
    )

The receiver compares the resulting values
against the corresponding fields in the
provider-signed delivery manifest.

## Delivery Validation Conditions

Before publishing the received file, the
application verifies:

1. Valid HTTP delivery framing.
2. Delivery body within the configured size limit.
3. Complete reception of the declared body.
4. Valid JSON representation.
5. Ed25519 delivery signature.
6. Expected provider identifier.
7. Expected provider key identifier.
8. Expected authorization identifier.
9. Expected authorization nonce.
10. Expected request representation.
11. Expected verification context.
12. Expected deterministic request.
13. Expected request binding.
14. Expected operation identifier.
15. Expected file SHA-256.
16. Valid declared file length.
17. Decoded file length matching the manifest.
18. Decoded file SHA-256 matching the expected digest.

The JSON parser rejects duplicate object keys
and nonfinite numeric constants.

The receiver also rejects the configured
policy-denial context:

    CTX_MP002_DIVERGE

These checks constrain acceptance of the
delivered file at the receiving endpoint.

They do not replace provider-side authorization
verification or persistent consumption.

## Exclusive File Publication

The receiver publishes validated file bytes
through the publish_exclusive function.

The publication procedure:

1. Creates a temporary file in the output directory.
2. Writes the verified bytes.
3. Flushes the temporary file.
4. Synchronizes the temporary file descriptor.
5. Creates the final output through an exclusive
   filesystem hard link.
6. Synchronizes the directory on POSIX systems.
7. Removes the temporary filename.

An existing destination is not overwritten.

The same publication procedure is used for the
retained signed delivery manifest.

The received file and receipt are published
as separate filesystem objects.

Their publication is not a single atomic
multi-file transaction.

## Delivery Acknowledgment

Following file and receipt publication, the
receiver calculates the SHA-256 digest of
the saved file.

The saved-file digest must match the expected
file digest.

The receiver returns an HTTP 200 response
containing:

    status
    authorization_id
    sha256
    size

The status value is:

    received

The receiving application also reports:

    FILE_RECEIVED

The application terminates after an accepted
delivery rather than remaining available as
a persistent file receiver.

The HTTP acknowledgment is distinct from the
provider-signed delivery manifest retained
as a receipt artifact.

The acknowledgment is not independently signed
by the receiving application.

## Rejection and Timeout Behavior

Invalid delivery submissions reaching the
receiver validation path are rejected.

The application reports:

    DELIVERY_REJECTED

The rejection response is:

    HTTP 400

Requests to an unsupported POST path receive:

    HTTP 404

If no saved receipt is established before
the reception loop terminates, the application
reports:

    NO_VERIFIED_FILE_RECEIVED

Normal exit status:

    0

Timeout or termination without a saved receipt:

    2

A receiver timeout does not establish that
provider authorization remained unconsumed.

A provider may consume authorization before
a delivery failure occurs.

The receiving application does not control
or restore provider consumption state.

## Retained Received File

File:

    test001.allowed.retry03.txt

Retained file size:

    22 bytes

SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

The file is retained as received endpoint
evidence.

It is not a reconstructed representation of
the requested file.

The file is associated with the retry03
authorization through the separately retained
signed delivery manifest.

## Retained Signed Delivery Manifest

File:

    test001.allowed.retry03.txt.receipt.json

The receipt artifact preserves the provider's
signed delivery metadata without duplicating
the delivered file bytes.

Retained envelope fields:

    alg
    manifest
    signature

Signature algorithm:

    Ed25519

Provider:

    PROVIDER_B

Authorization ID:

    62e5bc70954dd751826d853505fe2de720218e20994e9f0f2632b0066590dc60

Authorization nonce:

    11204628af727e4a7651c08f81531ab2

Verification context:

    CTX_FILE_ALLOW

Request representation:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

Binding:

    6041aa79175297c38486b38ca762aacad5f6ad80a20e48e0d212fcb8cad8e0c4

Operation identifier:

    1e0b87c8cc33247bbb612cd37200df33017c44fc8fa35c3e246b87f0c007f9be

Signed file length:

    22 bytes

Signed file SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

Receipt artifact SHA-256:

    dfb5e98c632b8e6573ebd4585738492774a5396c637a40f8c0b33c1c3e95228b

The signed manifest retains the complete
deterministic request object.

The receipt can be inspected independently
of the running receiving application.

Its signature can be verified using the
retained provider public key.

The retained file can be evaluated against
the signed digest and length.

The receipt is provider-signed metadata
preserved by the receiving endpoint.

It is not a receiver-generated digital
signature or independent nonrepudiation
statement from the Dell.

## Original Dell Fingerprint Manifest

File:

    FILE_DELIVERY_R1_DELL_SHA256SUMS.txt

The original fingerprint manifest identifies
six files collected from the Dell.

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

The original manifest retains the absolute
Linux source paths under:

    /home/seth/Downloads/

Those paths have not been rewritten to
match the repository layout.

The complete Dell directory is additionally
covered by the original experiment-level
evidence manifest:

    ../SHA256SUMS.txt

The original Dell manifest covers six
selected artifacts rather than every file
subsequently collected from the host.

## Requester Authority Boundary

The requester possesses a request and a
provider-issued authorization artifact.

The receiving application possesses the
expected authorization object and the
provider public verification key.

Neither possession nor local verification
confers provider execution authority.

The Dell does not:

- originate provider-issued authorization;
- enlarge the authorization scope;
- modify provider consumption state;
- restore consumed authorization;
- generate Provider B signatures;
- execute the provider-owned file operation;
- independently grant access to provider files;
- determine provider execution admissibility.

The receiving application controls whether
a delivered file is accepted and published
at its own receiving endpoint.

That decision is separate from the provider's
decision to authorize and execute the
requested operation.

## Implementation Limitations

The receiving application is a constrained
laboratory implementation.

Its limitations include:

- a fixed provider identifier;
- a fixed designated file path;
- a fixed expected file digest;
- a configured receiving endpoint;
- HTTP transport without built-in TLS;
- no independently signed receiver acknowledgment;
- no persistent receiver-side authorization ledger;
- no automatic recovery of partially published
  file and receipt pairs;
- no general-purpose file retrieval capability;
- no autonomous agent integration in this run.

The receiver loads the authorization object
from the locally supplied authorization package.

It does not independently verify the issuance
signature during receiver initialization.

Provider-side issuance-signature verification
remains a separate responsibility.

The receiving application authenticates the
provider-signed delivery manifest and checks
its association with the expected authorization.

Its one-shot acceptance state is local to
the running receiver process.

It does not independently establish persistent
provider authorization replay resistance.

The file and receipt are individually published
without overwriting existing destinations.

A failure between their publication operations
may leave an incomplete artifact pair.

These implementation limitations are retained
as part of the documented experimental scope.

## Scope

This directory documents the Dell requester,
receiving application, retained authorization
artifacts and received endpoint evidence.

It does not independently establish the complete
provider execution history or consumption state.

The retained artifacts must be interpreted
alongside the corresponding provider and
association recorder evidence.

Cross-component correlation, experimental
results, evidence provenance and supported
architectural conclusions are documented at
the experiment root.
