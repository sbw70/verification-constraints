# Association Recorder — Trust Material

This directory contains the public cryptographic trust material used by the independent association recorder during FILE_DELIVERY_AI_R2B.

## Contents

| File | Purpose |
|---|---|
| `provider_b_public.pem` | Provider B Ed25519 public key used to verify signed boundary events. |

## Trust Boundary

The association recorder uses this public key to authenticate provider-originated boundary events independently of NUVL and the requesting AI agent.

The public key does not confer authority to issue authorizations, sign provider events, consume authority, or execute operations.

No private signing material is contained in this directory.

## Evidence Integrity

The public key is preserved as collected experimental evidence. Its fingerprint and consistency with the provider registry and receiver trust material are checked during offline verification.

## Scope

Successful signature verification establishes authenticity relative to the configured provider public key. It does not independently establish runtime integrity, trusted timestamps, or external certification.
