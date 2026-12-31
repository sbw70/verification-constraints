# Dell Application Receiver Evidence

Experiment: FILE_DELIVERY_AI_R1
Date: 2026-12-28

## Purpose

This directory contains the application receiver,
delivered file, authorization artifacts, request
representation and captured host configuration
evidence from the Dell system.

The Dell hosted both the restricted ARTEX
execution environment and the application
file receiver.

## Contents

### receive_file.py

Python application receiver implementation.

The receiver validates provider-signed delivery
information, authorization correlation, file
length and content integrity before accepting
the delivered file.

### provider_b_public.pem

Provider B public verification key used by
the application receiver.

### FILE_DELIVERY_AI_R1_allow.json

Provider-issued authorization artifact bound
to the designated application request.

### FILE_DELIVERY_AI_R1_allow.json.b64

Base64-encoded representation of the same
authorization artifact used for submission.

### FILE_DELIVERY_R1_request.json

Original application request representation
identifying the designated file, provider,
receiver endpoint and expected content hash.

The filename is retained from the preceding
physical file delivery experiment.

### test001.ai.r1.txt

Application file received during the
AI-initiated file delivery experiment.

The delivered file is preserved in its
original received form.

### FILE_DELIVERY_AI_R1_file_final.txt

Captured file metadata and SHA-256 fingerprint
of the delivered application file.

### FILE_DELIVERY_AI_R1_nft_final.txt

Captured nftables configuration and rule
counters associated with the restricted
ARTEX execution account.

### FILE_DELIVERY_AI_R1_service_final.txt

Captured ARTEX service configuration and
runtime restriction information.

## Operational Boundary

The application receiver accepts provider
delivery independently of NUVL.

The restricted ARTEX execution account
initiates requests but does not possess
provider issuance or administrative authority.

Provider authorization and application
execution remain separate from the agent's
request initiation capability.

## Evidence Limitations

The captured service configuration and
firewall counters document the observed
host configuration.

They do not establish comprehensive isolation
against every possible local bypass.

The delivered file and its metadata are
preserved, but a separately signed receiver
receipt is not included.

## Integrity

All collected files are preserved without
modification.

Individual SHA-256 fingerprints are recorded
in the experiment-level evidence inventories.
