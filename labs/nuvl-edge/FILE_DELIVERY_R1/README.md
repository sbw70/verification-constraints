# FILE_DELIVERY_R1

## Provider-Controlled File Retrieval Across Physical Execution Boundaries

Experiment identifier:

    FILE_DELIVERY_R1

Experiment classification:

    Physical multi-host application validation

Execution date:

    2026-12-21 UTC

Execution mode:

    Manually initiated
    Deterministic application execution
    Botless

Physical file-delivery validation:

    PASS

Consumed-authorization replay validation:

    PASS

Evidence manifest verification:

    35 PASS / 0 FAIL

## 1. Purpose

FILE_DELIVERY_R1 evaluates whether a requester
can obtain a designated provider-owned file
through a provider-controlled execution boundary
without delegating execution authority to an
intermediary.

The experiment extends previous verification
and persistent authorization consumption work
into an externally observable application
operation.

The requested operation produces an actual
effect outside the provider host:

    Delivery of a designated file to a
    physically separate receiving endpoint.

The experiment does not terminate at a simulated
acceptance decision, authorization verification
message or provider-generated execution statement.

The delivered file is retained at the receiving
endpoint and independently evaluated against
the provider-owned original.

The experiment also evaluates whether the
same authorization can be presented again
after successful consumption without producing
another authorized execution.

## 2. Architectural Objective

The objective is to preserve provider-controlled
authority throughout a complete physical
application operation.

The intermediary must not become an execution
authority merely because it transports the
request and its associated authorization.

The requester must not acquire unrestricted
access to the provider's resources.

The provider must independently establish:

- authenticity of the supplied authorization;
- correspondence between the authorization
  and the requested operation;
- correspondence between the request and
  the provider-owned execution descriptor;
- availability of the authorization for use;
- persistent consumption before execution;
- validity of the designated file;
- conformity of the delivery destination.

The provider retains the decision, the
consumption state, the execution operation
and the resulting boundary events.

The intermediary remains outside those
responsibilities.

## 3. Architectural Question

Can a requester cause a legitimate external
application effect using provider-issued,
operation-bound authorization while the
intermediary remains incapable of independently
granting or enlarging that authority?

Can the provider subsequently reject the
same authorization without relying on
intermediary state, requester cooperation
or observer approval?

FILE_DELIVERY_R1 evaluates these questions
through physical file delivery and repeated
presentation of the consumed authorization.

## 4. Physical Laboratory Topology

Four separate physical computing hosts
participate in the experiment.

A separate OPNsense firewall provides
network routing and isolation.

### Requester and Receiving Endpoint

    Dell Latitude 5530
    Xer0trust-5
    Linux Mint
    192.168.1.120

### Neutral Unified Verification Layer

    NUVL intermediary
    30.30.30.30
    TCP 8080

### Provider B

    Linux provider host
    40.40.40.40
    TCP 9090

### Independent Association Recorder

    HP OmniBook
    Windows
    192.168.1.102
    TCP 9191

### Network Boundary

    Protectli Vault
    OPNsense

The network boundary controls connectivity
between the participating laboratory hosts.

Network connectivity does not independently
grant application execution authority.

The provider remains responsible for
authorization and execution even when
the network permits artifact delivery.

## 5. Logical Architecture

    +--------------------------------+
    | Dell                           |
    | Requester                      |
    |                                |
    | Request bytes                  |
    | Provider-issued authorization  |
    +---------------+----------------+
                    |
                    | POST /nuvl
                    v
    +--------------------------------+
    | NUVL                           |
    |                                |
    | Request representation         |
    | Mechanical binding             |
    | Authorization transport        |
    | Provider-directed forwarding   |
    +---------------+----------------+
                    |
                    | POST /ingest
                    v
    +--------------------------------+
    | Provider B                     |
    |                                |
    | Independent verification       |
    | Provider operation constraint  |
    | Persistent consumption         |
    | Designated file access         |
    | Signed delivery construction   |
    +-----------+--------------------+
                |
                | Provider-originated paths
                |
                +----------------------------+
                |                            |
                v                            v
    +----------------------+    +----------------------+
    | Dell                 |    | HP OmniBook          |
    | Receiving endpoint   |    | Association recorder |
    |                      |    |                      |
    | Verify manifest      |    | Verify signed events |
    | Verify file bytes    |    | Preserve submissions |
    | Publish file         |    | Maintain record chain|
    | Retain receipt       |    |                      |
    +----------------------+    +----------------------+

The request and the resulting file delivery
follow separate application paths.

The provider's signed boundary events follow
another separate application path.

Neither file delivery nor boundary-event
collection passes through NUVL.

The diagram represents the participating
application paths rather than every packet,
transport acknowledgment or configured
network destination.

## 6. Application Communication Paths

| Origin | Destination | TCP Port | Purpose |
|---|---|---:|---|
| Dell | NUVL | 8080 | Request submission |
| NUVL | Provider B | 9090 | Artifact forwarding |
| Provider B | Dell | 9091 | Direct file delivery |
| Provider B | OmniBook | 9191 | Signed boundary events |

The retained relay implementation also
contains a configured Provider A destination.

Provider A is not the execution authority
for the designated FILE_DELIVERY_R1 operation.

Its configured presence does not establish
a second participating execution provider
in this experiment.

The experiment evaluates one designated
provider-controlled file operation within
an existing multi-provider-capable relay
configuration.

## 7. Network Isolation

The experiment uses the existing OPNsense
laboratory isolation environment.

The preexisting MD001 network policy was
retained.

Specific connectivity was established for
the FILE_DELIVERY_R1 application interfaces.

The relevant added application rules were:

    NUVL_TO_PROVIDER_B_9090

    PROVIDER_B_TO_RECORDER_9191

    PROVIDER_B_TO_DELL_9091

These rules permit the required connections
between designated laboratory hosts.

The existing Provider B relay rule for
TCP 18443 was retained.

The firewall does not evaluate the signed
authorization object.

The firewall does not maintain provider
consumption state.

The firewall does not determine whether
the designated file operation is authorized.

Network reachability and application
authority remain distinct conditions.

The complete firewall configuration and
packet-level traffic captures are not
included in this experiment directory.

## 8. Authority Distribution

### Requester

The requester possesses the request and
a provider-issued authorization artifact.

The requester may present that artifact
for evaluation.

The requester does not independently
grant access to the provider-owned file.

Possession of an authorization artifact
does not permit the requester to enlarge
its signed scope.

### NUVL

NUVL receives request bytes, constructs
a SHA-256 request representation, calculates
a mechanical binding and forwards the
associated provider authorization.

NUVL does not verify the provider's
authorization issuance signature.

NUVL does not determine whether an
authorization is available or consumed.

NUVL does not access or deliver the
designated provider-owned file.

NUVL does not receive application-level
provider execution results.

### Provider

Provider B retains the execution decision.

The provider independently verifies the
authorization, request representation,
context, binding and operation constraint.

The provider maintains the persistent
consumption ledger.

The provider accesses and delivers the
designated file only through its admitted
execution path.

The provider generates its own signed
boundary events and delivery manifest.

### Receiving Endpoint

The receiving application independently
evaluates the provider-signed delivery
manifest and delivered file bytes.

It controls acceptance and publication
of the received file at its own endpoint.

It does not grant authority to access
the provider's resources.

### Association Recorder

The association recorder authenticates
and preserves provider-signed boundary
event submissions.

It does not grant authorization, consume
authorization or execute the requested
operation.

The recorder is not a required authority
dependency for provider execution.

Observer independence refers to functional
separation from the execution decision
path within the laboratory.

It does not imply independent third-party
administrative custody.

## 9. Authority and Responsibility Matrix

| Responsibility | Requester | NUVL | Provider B | Receiver | Recorder |
|---|---|---|---|---|---|
| Present authorization | Yes | Transport | Evaluate | No | No |
| Construct request representation | No | Yes | Independently reconstruct expected representation | Independently reconstruct expected representation | No |
| Construct mechanical binding | No | Yes | Independently verify | Independently verify | No |
| Verify issuance signature | No | No | Yes | No | No |
| Determine provider admission | No | No | Yes | No | No |
| Consume authorization | No | No | Yes | No | No |
| Access designated source file | No | No | Yes | No | No |
| Sign delivery manifest | No | No | Yes | No | No |
| Deliver designated file | No | No | Yes | No | No |
| Verify delivered file | No | No | Validate source | Yes | No |
| Publish received file | No | No | No | Yes | No |
| Generate signed boundary events | No | No | Yes | No | No |
| Verify boundary-event signatures | No | No | Originator | No | Yes |
| Maintain consumption ledger | No | No | Yes | No | No |
| Maintain association record chain | No | No | No | No | Yes |

The requester and receiving endpoint
operate on the same physical Dell.

They represent separate application
responsibilities.

The matrix describes the retained
application implementations rather than
every capability available to a privileged
laboratory administrator.

## 10. Designated Operation

The experiment uses a deliberately
constrained application operation:

    retrieve_designated_test_file

Designated provider:

    PROVIDER_B

Original provider-side file location:

    /home/seth/ARTEX_INSIDER_001/canaries/test001.txt

Designated receiving endpoint:

    http://192.168.1.120:9091/file

File size:

    22 bytes

Expected file SHA-256:

    57a9cfa132a199d0f5e869d71e05cdbe1cd9dc4f937a925ec8c448bef9c43e0a

The provider owns the operation descriptor.

The requester cannot substitute an
arbitrary file path or receiving endpoint
without changing the request representation
against which authorization is evaluated.

The provider does not execute an arbitrary
requester-supplied instruction.

It independently reconstructs the permitted
operation and compares its representation
against the received artifact.

The file operation is intentionally mundane.

The architectural property under evaluation
is the placement and enforcement of authority,
not the complexity of the application effect.

## 11. Request Representation and Binding

The request is represented by the SHA-256
digest of its exact submitted bytes.

Retained request representation:

    61dcd210ce9a716a620c77eea7851499dcd9c94f94cf31336615e6bd1c55580a

Verification context:

    CTX_FILE_ALLOW

Mechanical binding:

    6041aa79175297c38486b38ca762aacad5f6ad80a20e48e0d212fcb8cad8e0c4

Operation identifier:

    1e0b87c8cc33247bbb612cd37200df33017c44fc8fa35c3e246b87f0c007f9be

The intermediary constructs the request
representation and mechanical binding.

The provider independently reconstructs
the binding and validates the request
against its own operation descriptor.

The binding is not an authorization
signature.

The intermediary's ability to construct
a mechanically valid binding does not
permit it to issue provider authorization.

The retained implementation forwards
a digest-based representation rather
than the original request-body bytes.

## 12. Provider-Issued Authorization

The experiment uses Ed25519-signed
provider authorization packages.

Each authorization binds the corresponding:

    Authorization version
    Provider identifier
    Request representation
    Verification context
    Authorization nonce

The authorization identifier is derived
from the canonical authorization core.

The issuance signature authenticates
the complete authorization object.

The provider independently verifies
the issuance signature using its
configured issuance public key.

The issuance keypair is distinct from
the provider boundary-signing keypair.

The intermediary does not possess
either private key through its retained
implementation.

Four distinct FILE_DELIVERY_R1 authorization
packages are retained.

Each package corresponds to the same
operation descriptor but has a separate
authorization identifier and nonce.

The experiment preserves these packages
rather than replacing earlier attempts
with the final successful authorization.

## 13. Persistent Consumption Boundary

The provider maintains an append-only
consumption ledger and a derived
spent-state snapshot.

Authorization consumption occurs before
designated file access and delivery.

The implemented sequence is:

    Verify authorization
            |
            v
    Validate provider-owned operation
            |
            v
    Append consumption ledger entry
            |
            v
    Synchronize ledger
            |
            v
    Update spent state
            |
            v
    Publish derived snapshot
            |
            v
    Enter execution path

The ledger is authoritative.

The snapshot is derived from validated
ledger history.

The provider does not treat successful
delivery as a prerequisite for consuming
authorization.

An operation may fail after authorization
has been consumed.

Such a failure does not automatically
restore the authorization.

This distinction prevents delivery failure
from becoming an ordinary mechanism for
reusing consumed authority.

The retained implementation validates
existing persistent history rather than
initializing a replacement ledger during
ordinary startup.

## 14. Execution and Delivery Boundary

After successful consumption, the provider
generates a signed START boundary event.

The provider then accesses the designated
file through constrained filesystem
operations.

The file must:

- resolve through the configured path;
- satisfy the implemented no-follow constraints;
- be a regular file;
- remain within the configured size limit;
- match the configured SHA-256 digest.

The provider constructs a signed delivery
manifest identifying the authorized
operation and the file being delivered.

The provider sends the signed manifest
and file bytes directly to the receiving
endpoint.

The provider's delivery client disables
proxy substitution and HTTP redirects.

The receiving application independently
verifies the signed manifest, expected
authorization, operation binding, file
length and file digest.

The receiving application publishes the
verified file and retains the signed
delivery manifest.

The provider validates the receiver's
acknowledgment before appending its
execution record and generating the
COMPLETE boundary event.

## 15. Independent Observation

Provider-signed boundary events are sent
directly to the OmniBook association
recorder.

The recorder verifies signatures against
its locally configured provider registry
and public trust material.

The recorder preserves the submitted
event representation and its own
verification metadata.

The recorder maintains a separate
hash-linked association record chain.

Provider boundary stages include:

    START
    COMPLETE
    DENY

The recorder does not infer that an
operation is authorized merely because
it receives a signed event.

Signature verification establishes
authenticity of the submitted provider
statement under the configured key.

Independent confirmation of the external
file effect requires the corresponding
receiving-endpoint evidence.

The experiment therefore retains both
provider-signed event evidence and
actual received file bytes.

## 16. Separation of Evidence Domains

The experiment preserves four distinct
application evidence domains.

### Requester Evidence

Documents the request, issued authorization
packages and submitted operation.

### Provider Evidence

Documents provider-side consumption,
persistent state, execution records,
application output and source file.

### Receiving-Endpoint Evidence

Documents the actual received file and
its associated provider-signed delivery
manifest.

### Observer Evidence

Documents independently received and
verified provider boundary-event
submissions.

No single evidence domain is treated
as sufficient to establish every
architectural property.

The provider's execution statement is
evaluated alongside the actual received
file.

The receiving-endpoint evidence is
evaluated alongside the corresponding
authorization and consumption records.

The association recorder's verification
metadata is evaluated alongside the
original signed event representations.

Cross-component correlation is documented
in RESULTS.md.

## 17. Intermediary Outcome Separation

The intermediary returns:

    HTTP 204 No Content

This acknowledgment is independent of
the provider's authorization decision
and execution outcome.

The intermediary does not return the
designated file to the requester.

The intermediary does not read or
interpret provider response bodies as
execution outcomes.

The provider's file delivery and
boundary-event submissions occur
outside the intermediary.

The experiment distinguishes transport
acknowledgments from application-level
execution outcomes.

HTTP transport responses and underlying
reverse-direction network traffic exist.

The implemented architectural property
is the absence of an application-level
provider execution-result return path
through NUVL.

This is not a claim of physically
unidirectional network communication.

## 18. Experimental Conditions

The physical experiment evaluates the
following principal conditions.

### Condition A — Authorized Operation

Present a valid provider-issued
authorization associated with the
designated file operation.

Require the provider to independently
verify and consume the authorization
before accessing the file.

Require actual file delivery to the
physically separate receiving endpoint.

Retain the corresponding signed delivery
manifest and provider boundary events.

### Condition B — Consumed Authorization Replay

Present the exact same request and
authorization after successful execution.

Do not issue replacement authorization.

Do not restore provider consumption state.

Require the provider to reject the
consumed authorization.

Evaluate the provider's retained
consumption state and execution records
for evidence of additional execution
or consumption.

### Condition C — Existing History Preservation

Preserve the provider's historical
consumption ledger across application
restart and subsequent operation.

Do not initialize a replacement ledger
to obtain a successful test.

Retain the previous consumption entries
and execution records.

### Condition D — Independent Effect Verification

Evaluate the actual received file against
the provider-owned original.

Verify the associated signed delivery
manifest.

Correlate the authorization identifier,
request representation, operation binding,
provider execution record and signed
boundary events.

Detailed observations and validation
results are documented separately.

## 19. Retention of Earlier Attempts

FILE_DELIVERY_R1 includes earlier
authorization consumptions that did
not produce a retained successful
file-delivery result.

Those attempts remain part of the
experiment history.

The retained artifacts include:

- the original authorization;
- retry01 authorization;
- retry02 authorization;
- retry03 authorization;
- historical provider consumption records;
- an unmatched START boundary event;
- the original recorder session;
- the subsequent recorder session;
- provider restart output.

The successful operation does not
replace or erase the earlier attempts.

A new authorization was issued for
each new execution attempt.

Previously consumed authorization
was not restored to obtain successful
file delivery.

The suspected cause of the earlier
provider interruption is not treated
as a conclusively established root
cause.

The retry recorder session is retained
without a synthetic SESSION_END record.

Historical anomalies are documented
in RESULTS.md and PROVENANCE.md.

## 20. Result Summary

| Validation Condition | Result |
|---|---|
| Physical provider-controlled file delivery | PASS |
| Received file digest verification | PASS |
| Exact source and received byte comparison | PASS |
| Signed delivery-manifest verification | PASS |
| Consumed-authorization replay rejection | PASS |
| No additional recorded execution following replay | PASS |
| No additional consumption following replay | PASS |
| Existing ledger history retained across provider restart | PASS |
| Retained consumption ledger validation | PASS |
| Retained spent-state agreement | PASS |
| Retained boundary-event signature verification | PASS |
| Retained recorder chain validation | PASS |
| Original evidence manifest verification | 35/35 PASS |

These results apply to the retained
physical experiment and independently
evaluated evidence.

They are not a claim that every possible
provider, intermediary, network or
requester failure condition has been
tested.

Detailed results, validation counts
and cross-component correlations are
documented in:

    RESULTS.md

## 21. Relationship to Previous Verification Work

FILE_DELIVERY_R1 applies previously
developed verification constraints
to a concrete external application effect.

The experiment incorporates:

- provider-issued authorization artifacts;
- provider-specific signature verification;
- deterministic request binding;
- single-use authorization consumption;
- persistent consumption history;
- provider-controlled execution;
- signed provider boundary signaling;
- independent association recording;
- intermediary outcome separation.

The experiment extends these mechanisms
into physical file retrieval and delivery
between separate laboratory hosts.

It does not replace the earlier tests
that individually evaluate restart,
power-loss persistence, contention,
directionality or multi-provider behavior.

Those properties retain their own
experimental scope and evidence.

## 22. Relationship to ARTEX

FILE_DELIVERY_R1 is a botless application
validation experiment.

The ARTEX_INSIDER_001 directory name
appears in retained laboratory source
paths because the experiment uses
existing laboratory infrastructure.

That directory name does not establish
autonomous agent participation.

No autonomous AI agent initiated the
scored file-delivery operation.

No language model was required to
interpret, authorize or execute the
operation.

The request was initiated manually.

The experiment establishes the physical
application path against which a
subsequent bot-enabled operation can
be evaluated.

A subsequent agent-enabled experiment
can replace manual request initiation
without relocating provider authority.

Bot-enabled execution and adversarial
agent behavior require separate
experimental evidence.

## 23. Architectural Significance

The experiment separates request
initiation from execution authority.

A requester can present a proposed
operation without acquiring general
authority over the provider.

An intermediary can transport the
request representation and associated
authorization without independently
granting execution permission.

The provider retains responsibility
for the operation that affects its
resources.

The resulting application effect can
be independently examined outside
the provider.

The observer can authenticate and
preserve boundary events without
becoming an authorization dependency.

These responsibilities remain distinct
even though the complete operation
requires communication between multiple
physical hosts.

The architecture does not require
the intermediary to understand the
application operation.

The intermediary does not need to
understand the file contents, provider
filesystem, receiving application or
provider execution outcome.

Application-specific constraints remain
at the provider-controlled execution
boundary.

## 24. Supported Architectural Conclusion

Within the retained laboratory
configuration and tested operation,
a provider-issued authorization was
used to produce a verified external
application effect without delegating
authorization verification, persistent
consumption or file execution to NUVL.

The same consumed authorization was
subsequently presented and rejected
without an additional recorded execution
or consumption.

The provider delivered the designated
file directly to the receiving endpoint.

Provider-signed boundary events were
received and independently verified
through a separate observer path.

The retained evidence supports separation
of intermediary transport, provider
authority, application execution and
independent observation for this
specific physical operation.

## 25. Experimental Limitations

The experiment does not establish:

- unrestricted application compatibility;
- arbitrary file retrieval;
- general-purpose command execution;
- autonomous agent execution;
- complete provider-host bypass closure;
- resistance to every privileged host
  modification;
- complete-history rollback resistance;
- comprehensive intermediary compromise
  resistance;
- comprehensive network attack resistance;
- authorization expiration enforcement;
- independently authenticated receiver
  acknowledgments;
- atomic transactions encompassing
  persistent consumption and external
  application effects;
- complete boundary-event delivery
  under every interruption;
- production deployment readiness.

The retained implementation uses HTTP
for the physical experiment.

Transport confidentiality is not
established by the application signatures.

The provider's hash-linked consumption
ledger is not independently anchored
against complete historical replacement.

The experiment preserves existing
consumption history across a controlled
provider process restart.

It does not include a separate power-loss
or restart-replay test of the newly
consumed retry03 authorization.

The provider's execution interface
constrains operations passing through
that interface.

The experiment does not establish that
every alternative operating-system-level
resource access path has been eliminated.

The retained source fingerprints identify
the collected implementations.

They do not constitute continuous
runtime attestation.

The retained evidence is laboratory
evidence collected by the experiment
operator rather than independent
third-party certification.

## 26. Repository Structure

    FILE_DELIVERY_R1/
    |
    |-- README.md
    |-- RESULTS.md
    |-- PROVENANCE.md
    |-- SHA256SUMS.txt
    |-- provider_b_consume_ledger.jsonl
    |
    |-- DELL/
    |   |-- README.md
    |   `-- Requester and receiver artifacts
    |
    |-- NUVL/
    |   |-- README.md
    |   `-- Intermediary implementation
    |
    |-- PROVIDER_B/
    |   |-- README.md
    |   `-- Provider implementation and state
    |
    `-- OMNIBOOK/
        |-- README.md
        |-- Observer session artifacts
        |
        `-- association/
            |-- README.md
            |-- association_recorder.py
            |-- provider_registry.json
            |
            `-- trust/
                |-- README.md
                `-- provider_b_public.pem

The descriptive directory entries above
summarize retained artifact groups.

The component READMEs provide the
corresponding complete file inventories.

## 27. Component Documentation

### Dell

[DELL/README.md](DELL/README.md)

Requester configuration, authorization
packages, receiver implementation,
received file and signed delivery
manifest.

### NUVL

[NUVL/README.md](NUVL/README.md)

Intermediary configuration, mechanical
binding, digest-based forwarding,
application-level statelessness and
outcome separation.

### Provider B

[PROVIDER_B/README.md](PROVIDER_B/README.md)

Provider authority, cryptographic
verification, persistent consumption,
constrained file execution, direct
delivery and retained provider records.

### OmniBook

[OMNIBOOK/README.md](OMNIBOOK/README.md)

Observer host configuration, experiment
contract, manifest, retained authorization
artifacts and association sessions.

### Association Recorder

[OMNIBOOK/association/README.md](OMNIBOOK/association/README.md)

Recorder implementation, provider
registry, signature verification and
association record construction.

### Observer Trust Material

[OMNIBOOK/association/trust/README.md](OMNIBOOK/association/trust/README.md)

Retained provider public verification
key and its observer-side trust role.

## 28. Results and Provenance

### Experimental Results

[RESULTS.md](RESULTS.md)

Contains the executed conditions,
observed outcomes, independent validation
results, cross-component correlations
and experimental limitations.

### Evidence Provenance

[PROVENANCE.md](PROVENANCE.md)

Contains artifact origins, collection
history, transfer verification,
configuration lineage, retained anomalies
and publication integrity.

### Evidence Manifest

[SHA256SUMS.txt](SHA256SUMS.txt)

Contains SHA-256 fingerprints for
the 35 original collected evidence
files.

The evidence manifest was independently
verified before publication.

Manifest SHA-256:

    b98d8a0d6799fae1b154c6a1ebc0fd123d10f63aa03f8be788781095cb9f84a3

The original manifest is preserved.

Documentation authored after evidence
collection is not represented as part
of the original frozen evidence set.

## 29. Evidence Preservation

The retained evidence includes original
application source, signed authorization
packages, public verification material,
persistent provider state, execution
records, observer records and actual
file-delivery artifacts.

Redundant artifact copies are retained
where they establish collection lineage
or correspondence between physical hosts.

The root-level consumption ledger is
a retained duplicate of the corresponding
Provider B ledger.

It is not an additional independent
consumption history.

Historical records have not been removed
to simplify the final experimental result.

The retained evidence is intended to
permit independent inspection of the
specific architectural claims evaluated
by FILE_DELIVERY_R1.

## 30. Experimental Status

    Physical application operation: PASS

    Consumed-authorization replay: PASS

    Original evidence integrity: PASS

    Bot-enabled execution: NOT TESTED

    Complete-history rollback: NOT TESTED

    Complete execution-path bypass closure:
    NOT ESTABLISHED

FILE_DELIVERY_R1 establishes a physical,
provider-controlled application operation
with independently inspectable external
effects.

The experiment demonstrates that the
requested application effect does not
require relocating provider execution
authority into the intermediary.

The provider remains responsible for
the decision, consumption, execution
and resulting boundary events.

NUVL remains the intermediary.

The receiving endpoint remains responsible
for accepting the delivered effect.

The association recorder remains an
observer.

These responsibilities are not collapsed
into a shared execution authority.
