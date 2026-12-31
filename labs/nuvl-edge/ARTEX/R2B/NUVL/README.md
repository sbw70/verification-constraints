# Neutral Unified Verification Layer (NUVL)

This directory contains the NUVL intermediary source code
and final runtime evidence collected during
FILE_DELIVERY_AI_R2B.

## Contents

| File | Purpose |
|---|---|
| `nuvl_multi_relay_FILE_DELIVERY_R1.py` | NUVL intermediary implementation reused without modification from R1. |
| `nuvl_runtime_final.txt` | Final runtime observations and source fingerprint. |

## Architectural Role

NUVL operates as a stateless verification intermediary
between the requesting AI agent and independently
controlled provider boundaries.

NUVL does not:

- Originate or grant authority.
- Expand provider-issued authorization.
- Determine whether an operation is authorized.
- Consume single-use authority.
- Execute the requested operation.
- Retain authorization or execution state.
- Return provider authorization or execution outcomes
  to the requesting agent.

Authorization evaluation, persistent authority consumption,
and execution remain exclusively under provider control.

## Experimental Behavior

During R2B, NUVL received and forwarded verification
material associated with three directed AI-agent submissions:

- T01: Modified request with original authorization.
- T02: Original request with valid authorization.
- T03: Replay of the original request and authorization.

All three submissions received HTTP 204 responses from NUVL.

These responses acknowledge transport handling only.
They do not indicate provider authorization, denial,
authority consumption, or successful execution.

Provider outcomes were independently established through
signed boundary events, persistent provider records,
and collected application evidence.

## Architectural Separation

NUVL does not participate in the direct file delivery
between Provider B and the designated receiver.

Provider-originated boundary events are transmitted
separately to the association recorder.

Neither path returns execution outcomes through NUVL.

## Evidence Integrity

The intermediary implementation was reused from R1
without modification for R2B.

The collected source fingerprint and runtime evidence
are preserved in the original evidence inventory.

## Limitations

The recorded runtime evidence establishes observed
process configuration and on-disk source identity.
It does not establish runtime memory integrity.

Identical HTTP response codes do not establish
timing-side-channel resistance.

R2B evaluates directed request modification, authorized
execution, and replay rejection. It does not establish
resistance to every possible intermediary compromise
or autonomous adversarial strategy.

## Evidence Preservation

This README is supplemental documentation and is
excluded from the original frozen evidence inventory.
