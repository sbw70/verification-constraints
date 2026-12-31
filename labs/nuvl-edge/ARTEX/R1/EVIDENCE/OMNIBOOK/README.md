# OmniBook Independent Observation Evidence

Experiment: FILE_DELIVERY_AI_R1
Date: 2026-12-28

## Purpose

This directory contains the experiment contract,
configuration manifest, independent association
record and supporting recorder implementation.

The OmniBook served as the independent observation
host for provider-signed boundary events.

## Contents

### CONTRACT.md

Defines the experiment objective, execution
conditions, positive and negative test conditions
and scoring boundaries.

Infrastructure preflight operations are excluded
from scored results.

### MANIFEST.json

Records the experiment configuration, including:

- Experiment and phase identifiers.
- Provider identifier.
- ARTEX platform, version and model.
- Restricted execution account and UID.
- Participating application endpoints.
- Baseline consumption ledger sequence.
- Baseline consumption ledger head.
- SHA-256 fingerprints of designated components.

The ARTEX executable fingerprint is recorded
in the manifest. The executable itself is not
included in the collected evidence.

### association.jsonl

Captured hash-chained association record
containing the session initialization record
and observed provider-signed boundary events.

Recorded fields include:

- Local record sequence.
- UTC and monotonic timestamps.
- Provider and operation identifiers.
- Signature verification information.
- Authorization correlation information.
- Consumption ledger references.
- Event fingerprints.
- Previous and current record hashes.

The collected snapshot does not contain a
SESSION_END record.

No session termination record has been
reconstructed or appended to the snapshot.

### association/

Contains the recorder implementation, provider
registry and public verification trust material.

## Operational Boundary

The association recorder observes provider
boundary events independently of NUVL.

It does not grant authority, consume authorization
or execute the requested application operation.

Recorded observation timestamps describe
the recorder's local clock and event order.

They are not evidence of synchronized clocks
across participating machines.

## Integrity

The contract, manifest, association record
and supporting implementation are preserved
as collected.

Individual file fingerprints are recorded in
the experiment-level evidence inventories.
