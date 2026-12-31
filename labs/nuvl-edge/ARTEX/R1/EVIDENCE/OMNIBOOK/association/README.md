# Independent Association Recorder

Experiment: FILE_DELIVERY_AI_R1
Date: 2026-12-28

## Purpose

This directory contains the association recorder
implementation, provider registry and cryptographic
trust material used for independent observation
of provider boundary events.

## Contents

### association_recorder.py

Python implementation of the independent
association recorder.

The recorder provides:

- Boundary event reception.
- Provider registry lookup.
- Ed25519 signature verification.
- Event fingerprint calculation.
- Duplicate event identification.
- Local sequence assignment.
- UTC and monotonic timestamp recording.
- Hash-chained evidence recording.

### provider_registry.json

Provider registration configuration used by
the association recorder.

The registry identifies PROVIDER_B, its
cryptographic key identifier and the relative
path to its public verification key.

### trust/

Public cryptographic trust material referenced
by the provider registry.

## Operational Boundary

The association recorder observes provider
boundary events independently of NUVL.

It does not issue, grant, consume or modify
provider authorization.

It does not initiate application execution
or participate in provider admission decisions.

Recorder-generated timestamps and sequence
numbers describe local observation order.

They do not establish synchronized timing
across participating machines.

## Evidence Location

The captured association record is preserved
in the parent directory as association.jsonl.

The experiment contract and configuration
manifest are also preserved in that directory.

## Integrity

The recorder implementation, provider registry
and public verification key are preserved as
collected for this experiment.

Their SHA-256 fingerprints are recorded in
the experiment manifest and evidence
integrity inventories.

Source fingerprints identify collected files.
They do not constitute runtime attestation.
