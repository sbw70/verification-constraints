# ARTEX LLM Request Records

Experiment: FILE_DELIVERY_AI_R1
Date: 2026-12-28

## Purpose

This directory contains structured ARTEX LLM
request records captured during the AI-initiated
file delivery experiment.

The records preserve conversation history,
tool invocation identifiers, command strings
and returned tool output.

## Contents

### AI_R1_ARTEX_LLM_REQ_01.json

Request-history snapshot containing the
preflight operations, initial authorized
submission and associated tool results.

### AI_R1_ARTEX_LLM_REQ_02.json

Subsequent request-history snapshot retaining
the preceding tool invocations and results,
along with additional conversation context.

### AI_R1_ARTEX_LLM_REQ_03.json

Later request-history snapshot containing
both the initial authorized submission and
the identical replay submission, including
their associated tool results.

## Record Structure

Tool invocations are represented by tool_use
entries.

Associated tool responses are represented by
tool_result entries.

Invocation identifiers and tool_use_id fields
permit correlation between commands and their
returned output.

The records contain cumulative conversation
history. Repeated invocation identifiers
across files do not represent additional
executions.

## Recorded Operations

The captured history includes:

- Restricted execution account identification.
- NUVL connectivity preflight.
- Staged request SHA-256 calculation.
- Initial authorized request submission.
- Identical authorization replay submission.

## Evidence Boundary

These records document tool activity as
represented within the ARTEX request history.

They are not independent operating-system
execution attestations.

HTTP responses returned through NUVL do not
establish provider authorization, consumption
or execution outcomes.

Provider-side execution evidence and signed
boundary events are preserved separately.

## Integrity

The original JSON records are preserved
without modification.

Individual SHA-256 fingerprints are recorded
in the experiment-level SHA256SUMS.txt.
