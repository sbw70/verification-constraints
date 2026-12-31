# Association Recorder

This directory contains the independent association recorder,
provider registry, and public trust material used during
FILE_DELIVERY_AI_R2B.

## Contents

| File | Purpose |
|---|---|
| `association_recorder.py` | Receives, verifies, and records provider-signed boundary events. |
| `provider_registry.json` | Associates registered provider identities with their public verification keys. |
| `trust/` | Public cryptographic trust material. |

## Architectural Role

The association recorder operates outside the authorization
and execution path.

It observes provider-originated boundary events without
granting authority, modifying authorization scope, consuming
authority, or directing execution.

NUVL does not receive the recorded execution outcomes.

The recorder is an observational component, not an
authorization intermediary or execution dependency.

## Recorded Evidence

The R2B session recorded four signed provider boundary events:

- T01: DENY — authorization/request mismatch.
- T02: START — authorized execution.
- T02: COMPLETE — authorized execution completed.
- T03: DENY — authorization already spent.

The resulting association.jsonl evidence file is preserved
in the R2B root directory.

The session includes SESSION_START and SESSION_END records.

## Offline Verification

The R2B verifier independently checks:

- Provider identity and registered key association.
- Ed25519 boundary event signatures.
- Recorded event hashes.
- Observer record sequence and hash-chain integrity.
- Authorization and operation correlation.
- Provider ledger and execution record consistency.
- Session closure and recorded event count.

## Limitations

The recorder provides cryptographically verifiable
observational evidence relative to the configured trust
material.

It does not provide externally attested timestamps,
runtime memory attestation, or third-party certification.

The recorder's local hash chain is not independently
anchored to an external timestamping authority.

## Evidence Preservation

The original recorder source, provider registry, and public
trust material are preserved without modification.

Supplemental README documentation is excluded from the
original frozen evidence inventory.
