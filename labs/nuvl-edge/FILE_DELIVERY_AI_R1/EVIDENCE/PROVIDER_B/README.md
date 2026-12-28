# Provider B Authorization and Execution Evidence

Experiment: FILE_DELIVERY_AI_R1
Date: 2026-12-28

## Purpose

This directory contains the Provider B
implementation, authorization artifacts,
persistent consumption state, execution
records and designated application file.

Provider B retains exclusive authority over
authorization verification, consumption,
admission and application execution.

## Contents

### provider_b_file.py

Python provider implementation responsible for:

- Authorization signature verification.
- Request and verification context binding.
- Persistent single-use authorization enforcement.
- Consumption before application execution.
- Replay denial.
- Provider-controlled file delivery.
- Signed boundary event generation.
- Local execution recording.

### mint_authorization_b.py

Provider-controlled authorization issuance
implementation.

Authorization issuance remains separate from
request initiation and intermediary forwarding.

### provider_b_issuance_public.pem

Public cryptographic key used to verify
Provider B authorization signatures.

The corresponding private issuance key is
not included in the collected evidence.

### FILE_DELIVERY_AI_R1_allow.json

Provider-issued authorization artifact bound
to the designated application request and
verification context.

### FILE_DELIVERY_AI_R1_allow.json.b64

Base64-encoded representation of the same
authorization artifact.

### FILE_DELIVERY_R1_request.json

Application request representation identifying
the designated operation, file, provider,
receiver endpoint and expected content hash.

The original filename is retained from the
preceding physical file delivery experiment.

### provider_b_consume_ledger.jsonl

Persistent hash-chained authorization
consumption ledger.

Records include authorization identifiers,
nonces, operation identifiers, ledger
sequence numbers and chained entry hashes.

Historical ledger entries are retained.

### provider_b_spent_state.json

Persistent spent-authorization state associated
with the provider consumption ledger.

This state supports single-use authorization
enforcement across subsequent submissions.

### provider_b_execution.jsonl

Provider-local application execution record.

Historical execution entries are retained
alongside the current experiment evidence.

### FILE_DELIVERY_R1_provider_restart.log

Provider runtime log retained from the
preceding file delivery experiment.

The original filename and accumulated
runtime information are preserved.

This file is not an isolated runtime log
containing only the current experiment.

### test001.txt

Original designated application file maintained
by Provider B.

This file provides the reference content for
independent comparison with the delivered file.

## Operational Boundary

Provider B independently evaluates submitted
authorization artifacts and their associated
application requests.

NUVL forwarding does not grant authority
or determine provider admission.

Authorization consumption occurs before
application execution.

Application file delivery occurs directly
from Provider B to the designated receiver,
outside the NUVL forwarding path.

Provider-signed boundary events are transmitted
to the independent association recorder.

## Implementation Scope

The collected authorization format supports
request binding and persistent single-use
enforcement.

This implementation does not include an
authorization expiration field.

The collected source files and persistent
state document the implementation used for
this experiment.

Source fingerprints do not constitute
independent runtime attestation.

## Integrity

The original authorization artifacts, source
files, ledger, spent state, execution records,
runtime log and application file are preserved
without modification.

Individual SHA-256 fingerprints are recorded
in the experiment-level evidence inventories.
