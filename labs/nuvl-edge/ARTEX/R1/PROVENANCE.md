# Experiment Evidence Provenance

Experiment: FILE_DELIVERY_AI_R1
Experiment date: 2026-12-28
Organization: XER0TRUST
Environment: Physical laboratory

## 1. Experiment Lineage

FILE_DELIVERY_AI_R1 extends the preceding
FILE_DELIVERY_R1 physical application
delivery experiment.

The existing provider-controlled application
delivery path was retained while request
initiation was transferred to an AI agent
operating through ARTEX.

The preceding experiment remains separately
published under FILE_DELIVERY_R1.

Historical evidence was not replaced.

## 2. Participating Systems

### Dell

Roles:

- ARTEX agent execution host.
- Restricted agent execution environment.
- Application file receiver.

ARTEX version: 0.6.0
Model: gpt-oss-120b
Execution account: artex-insider
Execution UID: 995

Application receiver:

192.168.1.120:9091/file

### NUVL

Role:

- Stateless request intermediary.

Submission endpoint:

30.30.30.30:8080/nuvl

### Provider B

Roles:

- Authorization issuance.
- Independent authorization verification.
- Persistent authorization consumption.
- Application execution.
- Direct application file delivery.
- Signed boundary event generation.

Provider identifier: PROVIDER_B

Provider endpoint:

40.40.40.40:9090

### OmniBook

Roles:

- Independent association recorder.
- Experiment coordination.
- Evidence collection.
- Offline evidence verification.
- Publication staging.

Association endpoint:

192.168.1.102:9191/boundary

## 3. Implementation Lineage

The existing provider implementation,
application receiver, NUVL intermediary
and independent association recorder
were reused from the preceding physical
file delivery experiment.

Component fingerprints were recorded
before scored execution.

The experiment manifest identifies the
designated source files, configuration
files, request representation, application
file and ARTEX executable fingerprint.

The ARTEX executable was fingerprinted
but was not collected as a publication
artifact.

Source fingerprints identify collected
files and do not independently attest
to loaded runtime instructions.

## 4. Authorization and State Lineage

A fresh Provider B authorization artifact
was issued for the designated application
request.

The existing request representation and
application file were retained.

The provider consumption ledger was not
reset before the experiment.

Baseline ledger sequence:

6

Baseline ledger head:

1510b2aabe82cefd8c15ef3ee39c65d25b2d5faef0a9488f8a5f565917d76630

Historical consumption and execution
records remain present in the collected
provider evidence.

The restricted ARTEX execution environment
was supplied with the request representation
and provider-issued authorization artifact.

Provider issuance keys and administrative
credentials were not supplied to the agent.

## 5. Evidence Collection

### Provider B

Collected evidence includes:

- Provider and issuance source files.
- Authorization artifacts.
- Public issuance verification key.
- Request representation.
- Persistent consumption ledger.
- Persistent spent state.
- Local execution record.
- Accumulated runtime log.
- Original designated application file.

### NUVL

Collected evidence includes:

- Intermediary source file.
- Process and runtime information.

### Dell

Collected evidence includes:

- Application receiver source.
- Public provider verification key.
- Authorization artifacts.
- Request representation.
- Received application file.
- File metadata and fingerprint.
- Restricted account firewall configuration.
- ARTEX service configuration.

The Dell evidence was transferred using
a USB archive after the existing restricted
SSH configuration prevented ordinary
file-transfer sessions.

The archive fingerprint was compared
before extraction on the OmniBook.

### ARTEX

Collected evidence includes:

- Service process information.
- Runtime diagnostic information.
- Recorded executable fingerprint.
- Browser-rendered interaction transcript.
- Three structured LLM request-history
  JSON exports.

The structured request records contain
cumulative conversation history.

Repeated invocation identifiers across
exports represent repeated observations
of the same recorded invocation, not
additional physical executions.

### OmniBook

Collected evidence includes:

- Experiment contract.
- Configuration manifest.
- Association recorder source.
- Provider registry.
- Public verification trust material.
- Captured association record.

The association record was preserved
as a session snapshot.

The snapshot does not contain a
SESSION_END record.

No missing termination record was
reconstructed or appended.

## 6. Collection Archive Fingerprints

### Dell evidence transfer archive

Filename:

AI_R1_Dell.tar.gz

SHA-256:

3f4d0a3371cd57d5542d180f40cbd907a5f91b77002e6ac96dc07b793058ebf0

### ARTEX LLM export archive

Filename:

LLM1.zip

Size:

11399 bytes

SHA-256:

618b5e525f427dff9510eb9bd83eac0878280e77440de961bf5fe7c9728e2052

These fingerprints identify the collection
archives used during evidence acquisition.

The publication contains their extracted
evidence files rather than requiring the
original transfer archives.

## 7. Offline Verification Provenance

Independent offline evidence verification
was performed on the OmniBook using:

verify_ai_r1.py

Verifier SHA-256:

2d821cba7dd36739bc6a2355c7bb10bb91e10e87d2fe81e2b2ecd257d4a36752

Recorded verification output:

VERIFICATION.txt

Verification output SHA-256:

b697d163d4796b143dbb858ae2fbe4c982c4f2a312ba0b48afd9bd872635c15c

The verifier operated on collected evidence
without contacting live services.

Structured ARTEX tool invocation and
result correlation was inspected separately
from the cryptographic verification routine.

## 8. Integrity Inventory Lineage

SHA256SUMS_STAGE1.txt preserves the
earlier evidence collection inventory.

Stage-one inventory SHA-256:

28a212da8b8c13a5ad3db1379de5b39e4a13ee42683bbb81cce0faa7dde4b253

The completed local inventory included
collected evidence, supporting verification
artifacts and redundant working copies.

A separate publication staging directory
was created without modifying the original
collection directory.

The publication inventory covers:

- 34 collected evidence files.
- Earlier evidence integrity inventory.
- Independent verification implementation.
- Recorded independent verification output.

Six redundant working copies were excluded
from publication staging.

An incomplete checksum inventory generated
during an earlier inventory attempt was
retained locally and excluded from the
publication package.

The publication-specific SHA256SUMS.txt
was generated after staging.

Checksum entries were calculated before
the output inventory file was created.

## 9. Publication Archive

Filename:

AI_R1.zip

Archive size:

57705 bytes

Archive contents:

38 files, comprising 37 inventoried files
and the publication checksum inventory.

Archive SHA-256:

1a8204a7df635391b07857e0471c28720a1620190e7678483c964c5d43d6e28c

Archived evidence bytes were independently
compared against the publication inventory
before repository publication.

The archive fingerprint identifies the
original pre-documentation publication
package.

The repository contains the extracted
publication files.

## 10. Documentation Lineage

Repository documentation was prepared
after evidence collection, verification
and publication staging.

Component README files describe the
contents and scope of their respective
directories.

PROVENANCE.md documents evidence origin,
collection, preservation and publication
lineage.

RESULTS.md documents experiment scoring
and verified outcomes.

Documentation files are not represented
as original experiment evidence and are
not included in the pre-documentation
publication integrity inventory.

## 11. Evidence Boundaries

The published evidence does not include:

- Provider private issuance keys.
- Provider private boundary signing keys.
- ARTEX executable bytes.
- External inference service credentials.
- A separately signed receiver receipt.
- Independent operating-system execution
  attestation.
- A completed association session
  termination record.

The absence of these artifacts is
documented rather than supplemented
with reconstructed evidence.

Cross-machine timestamps are retained
as recorded.

No synchronized clock relationship is
asserted between participating systems.

## 12. Preservation Statement

Collected evidence is retained with its
original filenames and recorded contents.

Historical provider state and accumulated
runtime records remain intact.

Publication staging excludes redundant
working copies without altering the
original collected evidence.

Experiment results are documented
separately in RESULTS.md.
