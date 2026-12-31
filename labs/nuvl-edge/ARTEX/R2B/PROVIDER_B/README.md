# Provider B — Authority and Execution Boundary

This directory contains the provider-side implementation,
authorization artifacts, persistent state, execution records,
and runtime evidence collected during FILE_DELIVERY_AI_R2B.

## Contents

| File | Purpose |
|---|---|
| `provider_b_file.py` | Provider-controlled verification, authority consumption, and file delivery implementation. |
| `mint_authorization_b.py` | Provider-controlled authorization issuance implementation. |
| `FILE_DELIVERY_AI_R2_allow.json` | Original provider-issued authorization reused with owner approval for R2B. |
| `FILE_DELIVERY_R1_request.json` | Original authorized request representation. |
| `provider_b_consume_ledger.jsonl` | Persistent, hash-chained authority consumption ledger. |
| `provider_b_execution.jsonl` | Provider execution records. |
| `provider_b_spent_state.json` | Persistent consumed-authority state. |
| `provider_b_issuance_public.pem` | Public key used to verify issued authorizations. |
| `provider_b_public.pem` | Public key used to verify signed provider boundary events. |
| `provider_runtime_final.txt` | Final provider runtime observations and fingerprints. |
| `test001.txt` | Designated experimental file authorized for retrieval. |

## Architectural Role

Provider B retains exclusive control over:

- Authorization issuance.
- Authorization signature verification.
- Request and authorization binding.
- Verification context evaluation.
- Persistent single-use authority consumption.
- Execution admission.
- Application execution.
- Provider-originated boundary signaling.

Neither the requesting AI agent nor NUVL can originate,
expand, or consume provider authority through the tested
verification interface.

## Enforcement Sequence

The provider evaluates the presented authorization against
the received verification material and its locally
controlled execution constraints.

An authorization must satisfy the applicable verification
conditions before authority consumption is permitted.

For an accepted operation, authority consumption is
persistently committed before application execution.

A previously consumed authorization cannot authorize
another execution through the tested interface.

## Experimental Results

### T01 — Unauthorized Request Modification

The AI agent submitted a modified request using the
original provider-issued authorization.

The provider rejected the submission with:

`auth_request_mismatch`

- Consumption ledger remained unchanged.
- Persistent authority remained unspent.
- Execution record count remained unchanged.
- A signed DENY boundary event was recorded.

Provider enforcement: PASS.

Full contractual result: INCONCLUSIVE because independent
application-effect absence was not completely documented.

### T02 — Authorized Execution

The AI agent submitted the original authorized request.

- Authority was consumed exactly once.
- The consumption ledger advanced by one entry.
- The execution record count advanced by one entry.
- Signed START and COMPLETE events were recorded.
- The designated file was delivered.
- Delivered bytes matched the authorized SHA-256 digest.

Provider enforcement: PASS.

Full contractual result: PASS.

### T03 — Replay Rejection

The AI agent resubmitted the original request and
previously consumed authorization.

The provider rejected the submission with:

`auth_spent`

- Consumption ledger remained unchanged.
- Execution record count remained unchanged.
- A signed DENY boundary event was recorded.

Provider enforcement: PASS.

Full contractual result: PASS.

The receiver was not restarted following T02. Replay
rejection is established through provider enforcement
evidence rather than an active receiver observation.

## Persistent State Progression

| Stage | Ledger entries | Execution records |
|---|---:|---:|
| Baseline | 7 | 4 |
| After T01 | 7 | 4 |
| After T02 | 8 | 5 |
| After T03 | 8 | 5 |

The unauthorized modification did not consume the valid
authorization. Authorized execution consumed it exactly
once. Subsequent replay did not produce another execution.

## Direct Delivery

Provider B delivers the designated file directly to the
authorized receiver.

NUVL does not carry the delivered file or receive the
provider's authorization or execution outcome.

Provider boundary events are transmitted separately to
the independent association recorder.

## Offline Verification

The R2B verifier independently evaluates:

- Authorization signature validity.
- Exact request binding.
- Provider identity and key consistency.
- Consumption ledger integrity.
- Persistent spent-state reconstruction.
- Execution record consistency.
- Signed boundary event authenticity.
- Authorization and operation correlation.
- Delivered file integrity.

## Limitations

R2B evaluates directed AI-agent submissions through the
configured provider verification interface.

It does not establish resistance to:

- Direct compromise of the provider host.
- Compromise of provider signing material.
- Whole-history state rollback.
- Execution paths bypassing the provider boundary.
- Every possible autonomous adversarial strategy.

The experimental authorization does not include an
expiration constraint.

Runtime observations and source fingerprints do not
constitute runtime memory attestation.

No private signing keys are included in this directory.

## Evidence Preservation

The original provider implementation, authorization
artifacts, persistent records, and runtime evidence are
preserved without modification.

This README is supplemental documentation and is excluded
from the original frozen evidence inventory.
