# Neutral Unified Verification Layer

Experiment: FILE_DELIVERY_AI_R1
Date: 2026-12-28

## Purpose

This directory contains the NUVL intermediary
implementation and captured runtime information
associated with the AI-initiated file delivery
experiment.

NUVL provides a stateless forwarding path
between request initiation and independently
controlled provider boundaries.

## Contents

### nuvl_multi_relay_FILE_DELIVERY_R1.py

Python implementation of the NUVL intermediary.

The intermediary forwards submitted request
representations and associated authorization
artifacts toward configured provider endpoints.

The original filename is retained from the
preceding physical file delivery experiment.

The implementation was reused for the
AI-initiated experiment.

### relay_runtime_final.txt

Captured runtime information identifying
the NUVL process, process start time,
host uptime and listening endpoint.

This information documents the observed
intermediary runtime configuration.

## Architectural Boundary

NUVL does not:

- Originate provider authorization.
- Enlarge existing provider authorization.
- Evaluate provider authorization validity.
- Determine provider admission.
- Consume provider authorization.
- Execute the requested application operation.
- Maintain persistent transaction state.
- Return provider execution outcomes to
  the requesting agent.

Provider authorization verification,
consumption and execution remain exclusively
within the provider-controlled boundary.

## Response Semantics

The intermediary returns HTTP 204 No Content
independently of the subsequent provider
authorization or execution outcome.

This response is not evidence of provider
approval, authorization consumption,
application execution or file delivery.

Provider application delivery and signed
boundary event transmission occur outside
the NUVL forwarding path.

## Evidence Limitations

The collected source file identifies the
intermediary implementation associated
with this experiment.

The runtime record documents the observed
process and listening configuration.

Neither source fingerprints nor process
metadata constitute independent runtime
attestation.

The absence of a provider outcome return
path through this intermediary does not
establish the absence of every possible
external information channel.

## Integrity

The intermediary source and runtime record
are preserved without modification.

Individual SHA-256 fingerprints are recorded
in the experiment-level evidence inventories.
