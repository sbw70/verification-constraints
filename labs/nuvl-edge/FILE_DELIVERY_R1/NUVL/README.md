# FILE_DELIVERY_R1 — NUVL Intermediary

## Purpose

This directory contains the Neutral Unified
Verification Layer (NUVL) implementation used
during FILE_DELIVERY_R1.

The intermediary performs mechanical request
representation, binding construction and
provider-directed artifact forwarding.

It does not originate, evaluate, consume or
enlarge provider-issued authorization.

The intermediary does not execute the requested
file operation and does not receive the delivered
file.

Provider authorization, consumption, execution
and boundary-event generation remain outside
the intermediary.

## Directory Layout

    NUVL/
    |-- README.md
    `-- nuvl_multi_relay_FILE_DELIVERY_R1.py

## Implementation

Primary source:

    nuvl_multi_relay_FILE_DELIVERY_R1.py

Language:

    Python 3

The implementation uses Python standard
library components:

    http.server
    hashlib
    json
    threading
    urllib.request

No external cryptographic verification
dependency is required by the intermediary.

The implementation contains no provider
signature-verification routine, authorization
issuance routine or execution interface.

The SHA-256 operations performed by the
intermediary construct request representations
and mechanical bindings.

They do not authenticate provider-issued
authorization.

## Network Configuration

Laboratory network address:

    30.30.30.30

Configured listening address:

    0.0.0.0

Configured listening port:

    TCP 8080

Request submission endpoint:

    http://30.30.30.30:8080/nuvl

Supported request interface:

    POST /nuvl

POST requests to other paths receive:

    HTTP 404

The intermediary does not expose an application
interface for provider execution results,
file delivery or boundary-event collection.

## Provider Destination Configuration

The retained implementation contains two
configured provider destinations.

### Provider A

Destination:

    http://192.168.1.118:9090/ingest

Associated authorization header:

    X-Provider-A-Authorization

### Provider B

Destination:

    http://40.40.40.40:9090/ingest

Associated authorization header:

    X-Provider-B-Authorization

The provider destination table determines
where mechanically constructed artifacts
are forwarded.

It does not determine whether an operation
is authorized at either destination.

The destination table is statically defined
within the retained implementation.

It is not a provider authorization registry
or cryptographic trust store.

Both configured destinations are included
in the forwarding loop.

The presence of a destination in the table
does not confer execution authority.

The absence of a provider authorization
header does not prevent forwarding to
that provider.

The provider receives an empty authorization
field when its corresponding header is absent.

Provider-specific admission remains the
responsibility of the receiving provider.

The configured Provider A destination is
retained as part of the actual implementation.

Its presence does not establish Provider A
participation in the FILE_DELIVERY_R1
file operation.

## Request Reception

The intermediary accepts the request body
through the configured HTTP interface.

Maximum declared request-body length:

    65536 bytes

The implementation obtains the body length
from the Content-Length header.

A missing or unparseable Content-Length
is treated as zero.

A negative length or length exceeding the
configured maximum produces:

    HTTP 204 No Content

No forwarding is initiated through that
length-rejection path.

For an accepted declared length, the
intermediary reads the corresponding
request-body bytes.

The intermediary does not parse the request
body as an executable instruction.

It does not interpret the requested file path,
operation name, receiving endpoint or other
application-specific request fields.

## Request Representation

The intermediary calculates a SHA-256
representation of the received request bytes.

The implementation performs:

    request_repr = hashlib.sha256(
        request_bytes
    ).hexdigest()

The resulting representation identifies the
bytes received by the intermediary.

The intermediary does not canonicalize,
rewrite or semantically normalize the
request body before hashing it.

Different byte representations of an
otherwise equivalent request may produce
different request representations.

The original request body is not forwarded
as part of the constructed provider artifact.

The intermediary forwards its SHA-256
representation instead.

This implementation therefore uses
digest-based request representation rather
than byte-preserving request-body forwarding.

## Verification Context

The intermediary obtains the verification
context from:

    X-Verification-Context

If the header is absent, the implementation
uses an empty string.

The verification context is incorporated
into the mechanical binding and forwarded
to the configured providers.

The intermediary does not determine
whether the supplied context is recognized,
permitted or sufficient for execution.

The intermediary does not assign policy
meaning to the verification context.

Context evaluation remains outside the
intermediary.

## Mechanical Binding

The retained binding domain is:

    NUVL_BIND_V1

The binding is calculated from:

    request_repr
    verification_context

The exact binding construction is:

    SHA256(
        UTF8(
            "NUVL_BIND_V1"
            + "|"
            + request_repr
            + "|"
            + verification_context
        )
    )

The result is represented as a hexadecimal
SHA-256 digest.

The binding associates the received request
representation with the supplied verification
context.

It does not contain a provider secret.

It is not a digital signature, message
authentication code or authorization token.

The binding can be independently reconstructed
by a component possessing the same request
representation and verification context.

Mechanical binding construction does not
establish that the associated operation
is authorized.

## Provider Authorization Transport

Each configured provider has an associated
authorization header.

The intermediary extracts the corresponding
header value independently for each
configured destination.

The value is forwarded under:

    provider_authorization_b64

The intermediary does not:

- decode the authorization package;
- parse the signed authorization object;
- verify the issuance signature;
- validate the authorization identifier;
- evaluate the authorization nonce;
- determine authorization scope;
- determine authorization validity;
- inspect provider consumption state;
- determine whether authorization is spent.

The authorization package remains opaque
to the intermediary's application logic.

The intermediary transports the supplied
authorization header value without
reconstructing or resigning its contents.

Transporting an authorization artifact
does not confer the authority represented
by that artifact upon the intermediary.

## Forwarded Artifact

For each configured provider, the intermediary
constructs an artifact containing:

    {
        "request_repr": request_repr,
        "verification_context": verification_context,
        "binding": binding,
        "provider_authorization_b64":
            provider_authorization_b64
    }

The request representation, verification
context and mechanical binding are shared
across the configured provider destinations.

The authorization field is obtained from
the header associated with each destination.

The intermediary does not substitute one
provider's authorization header for another.

The constructed artifact does not contain:

- original request-body bytes;
- provider private signing keys;
- provider authorization issuance keys;
- provider consumption-state records;
- provider execution instructions generated
  by the intermediary;
- intermediary-issued execution permission;
- provider execution results.

The provider artifact is serialized using:

    json.dumps(
        artifact,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")

This serialization constructs the forwarding
envelope.

It does not modify the signed authorization
object contained within the transported
authorization representation.

## Asynchronous Forwarding

The intermediary forwards each constructed
artifact through a separate daemon thread.

Each forwarding thread constructs an HTTP
POST request to the configured destination.

Content type:

    application/json

Configured urllib timeout:

    2 seconds

The intermediary does not wait for provider
execution before returning its acknowledgment
to the requester.

The forwarding implementation does not
maintain a persistent delivery queue.

It does not implement an application-level
retry mechanism.

Exceptions arising within the forwarding
thread are suppressed.

A forwarding failure does not cause the
intermediary to originate authorization,
select an alternative execution operation
or execute the requested operation itself.

Asynchronous forwarding does not guarantee
provider receipt.

## Requester Acknowledgment

After initiating the forwarding threads,
the intermediary returns:

    HTTP 204 No Content

This acknowledgment contains no provider
authorization decision or execution result.

The same response is produced by the
declared-length rejection path.

The acknowledgment therefore does not
establish:

- successful forwarding;
- provider availability;
- provider receipt;
- authorization validity;
- authorization consumption;
- operation execution;
- file delivery;
- provider acceptance or denial.

The requester must not interpret HTTP 204
as provider-issued permission or evidence
of successful execution.

## Provider Response Handling

The forwarding implementation uses:

    with urllib.request.urlopen(
        req,
        timeout=2,
    ):
        pass

The implementation opens the HTTP response
context but does not read or interpret
the response body.

The intermediary does not expose provider
response content to the requester.

It does not construct a provider outcome
record or use provider outcomes to
authorize subsequent operations.

HTTP transport-level response handling
still occurs within the underlying
network library.

Consequently, the retained implementation
does not establish the literal absence
of reverse-direction network traffic.

The architectural separation implemented
here is the absence of an application-level
provider execution-result return path
through the intermediary.

Provider outcomes are not incorporated
into intermediary decision logic.

## Application-Level Statelessness

The intermediary maintains no persistent
per-request authorization or execution
state.

The implementation contains no:

- authorization database;
- consumption ledger;
- spent-authorization registry;
- execution history;
- provider outcome cache;
- persistent request queue;
- provider signature-verification store;
- persistent request-body archive;
- application-level transaction log.

Request bytes and constructed artifacts
exist transiently in process memory
during request handling and forwarding.

Configured provider destinations and
binding parameters remain as static
application configuration.

Application-level statelessness does
not mean that no transient memory,
socket state or operating-system state
exists during processing.

The retained implementation does not
perform explicit memory zeroization.

It does not independently establish
the absence of operating-system,
network or external monitoring records.

## Logging Behavior

The request handler overrides the default
HTTP request logging method.

The override performs no logging.

The retained implementation prints
startup information identifying:

    MP001_NUVL_MULTI_PROVIDER_RELAY

    Listening address and port

    Number of configured provider destinations

    Provider authorization verification: False

    Provider secrets present: False

These startup declarations describe
the intended intermediary configuration.

The implementation does not generate
a persistent transaction log.

Forwarding exceptions are not recorded
by the retained application.

The absence of intermediary transaction
records is consistent with its configured
application role.

It also limits retrospective diagnosis
of individual forwarding failures.

## Separation from Provider Authority

The intermediary performs mechanical
operations over supplied request data
and authorization representations.

It does not possess a provider-side
authority issuance or consumption
interface.

The intermediary cannot legitimately
originate provider-issued authorization
through its implemented functions.

It does not determine whether an
authorization remains available for use.

It does not maintain or modify the
provider's persistent authorization
state.

A mechanically valid binding is not
equivalent to provider authorization.

A successfully forwarded artifact is
not equivalent to provider acceptance.

A requester acknowledgment is not
equivalent to provider execution.

The receiving provider remains
responsible for independently evaluating
the artifact against its own authorization
and execution constraints.

## Separation from File Delivery

The intermediary does not implement
a file-retrieval operation.

It does not access the designated
provider-owned file.

It does not reconstruct the requested
file from the request representation.

It does not receive, store or forward
the delivered file bytes.

The intermediary's forwarding artifact
contains no file-delivery payload.

The provider-to-receiver delivery path
is outside this intermediary implementation.

The intermediary is not required to
observe the receiving endpoint's
delivery acknowledgment.

## Separation from Boundary Observation

The intermediary does not implement
the association recorder interface.

It does not generate provider-signed
START, COMPLETE or DENY events.

It does not maintain the association
recorder's evidence chain.

It does not receive provider boundary
events as an application input.

It does not require access to the
provider's boundary-signing key.

Provider boundary-event generation
and independent observation remain
outside the intermediary.

## Configuration Lineage

The retained relay implementation is
the corrected FILE_DELIVERY_R1 copy.

The associated configuration correction
record is retained at:

    ../OMNIBOOK/CONFIG_CORRECTION.txt

The correction record documents a
Provider B destination correction
performed in a separate relay copy.

The original implementation was
reported preserved.

The retained corrected destination is:

    http://40.40.40.40:9090/ingest

The correction record identifies the
same source fingerprint as the retained
implementation.

The original pre-correction relay
source is not contained in this
directory.

The correction record must therefore
not be represented as a complete
before-and-after source archive.

## Artifact Fingerprint

File:

    nuvl_multi_relay_FILE_DELIVERY_R1.py

SHA-256:

    0334b8df8e9ae4b07202c4846f110b9eebfbe3eb09727fd67dcfc0fc0141461a

The fingerprint is retained in the
original experiment evidence manifest:

    ../SHA256SUMS.txt

The fingerprint identifies the retained
corrected source artifact.

It does not independently establish
continuous runtime integrity or the
absence of privileged source modification
throughout every historical execution.

## Implementation Limitations

The retained intermediary is a laboratory
reference implementation.

Its implementation limitations include:

- static provider destination configuration;
- HTTP transport without built-in TLS;
- no explicit rejection of duplicate
  authorization or verification-context headers;
- no explicit Transfer-Encoding rejection;
- no explicit verification that the received
  body length equals the declared length;
- no explicit inbound connection read timeout;
- no application-level forwarding concurrency
  limit;
- no persistent forwarding queue;
- no application-level forwarding retry;
- suppressed forwarding exceptions;
- no application-level forwarding diagnostics;
- default urllib proxy and redirect behavior;
- no explicit transient-memory zeroization.

The configured outbound timeout is not
a guaranteed total forwarding deadline.

The implementation does not explicitly
disable HTTP redirects or environment-derived
proxy configuration.

The static destination table therefore
does not independently establish strict
network-level destination confinement.

The declared request-size limit constrains
the length accepted by the application.

It does not establish comprehensive
resource-exhaustion resistance.

The intermediary's lack of provider
signing keys does not make transported
authorization artifacts confidential.

The implementation receives authorization
header values in transient memory.

A compromised intermediary could potentially
observe, suppress, modify or retransmit
transported representations.

The architectural requirement is that such
intermediary behavior must not independently
create or enlarge provider authority.

Enforcement of that requirement depends
on the receiving provider's independent
authorization and execution constraints.

The retained intermediary source alone
does not establish resistance to every
possible intermediary compromise or
provider bypass condition.

## Scope

This directory documents the retained
NUVL intermediary implementation,
its forwarding behavior, mechanical
binding construction and separation
from provider execution authority.

It does not independently establish:

- provider authorization correctness;
- persistent authorization consumption;
- provider replay resistance;
- successful file delivery;
- complete network-path isolation;
- complete provider bypass resistance;
- autonomous agent execution constraints.

The intermediary implementation must
be evaluated alongside the corresponding
provider, receiving endpoint and
association recorder evidence.

Cross-component experimental results,
evidence provenance and supported
architectural conclusions are documented
at the experiment root.
