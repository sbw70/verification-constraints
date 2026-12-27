# FILE_DELIVERY_R1 — Association Trust

## Purpose

This directory contains the public cryptographic trust
anchor used by the independent association recorder
during FILE_DELIVERY_R1.

The trust anchor allows the recorder to authenticate
boundary events signed by Provider B.

It does not confer authorization, execution authority,
or provider signing capability upon the recorder.

## Directory Contents

    trust/
    |-- README.md
    `-- provider_b_public.pem

## Provider Public Key

File:

    provider_b_public.pem

Algorithm:

    Ed25519

Registered provider:

    PROVIDER_B

Key representation:

    PEM-encoded public key

The retained public key is:

    -----BEGIN PUBLIC KEY-----
    MCowBQYDK2VwAyEAS8UuJOfNIxN8V4VLx296PYW0zJHpm4hjsb/EHMTI0HA=
    -----END PUBLIC KEY-----

## Registered Key Identity

The provider registry located at:

    ../provider_registry.json

associates PROVIDER_B with this public key through
the following relative path:

    trust/provider_b_public.pem

Registered key identifier:

    sha256:d0555d72168b3a0a63ce9bbe002445203f32c4e56ea253ba77442515af7d5fb3

The recorder derives the key identifier from the raw
public key and compares it against the registered
identifier when loading the provider registry.

A mismatch prevents successful registry loading.

## File Integrity

SHA-256 of the retained PEM file:

    6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

The PEM file fingerprint and registered key identifier
are distinct values.

The file fingerprint identifies the complete PEM file
representation.

The registered key identifier identifies the underlying
raw public key.

The PEM file fingerprint is retained in the original
FILE_DELIVERY_R1 evidence manifest:

    ../../../SHA256SUMS.txt

## Key Provenance

The association recorder uses a copy of the Provider B
public boundary-signing key.

Corresponding copies are retained at:

    ../../../PROVIDER_B/provider_b_public.pem

    ../../../DELL/provider_b_public.pem

All three PEM files were independently compared during
evidence validation.

All three produced the same SHA-256 file fingerprint.

No key substitution or regeneration was performed
during evidence collection.

## Cryptographic Role

This key is used to verify Provider B boundary-event
signatures.

The recorder verifies Ed25519 signatures over the
canonical event representation prefixed with:

    NUVL-MP-BOUNDARY-v1|

This separates the boundary-event signature domain
from other signed artifact domains.

The public key does not allow the recorder to generate
Provider B signatures.

## Distinction from Issuance Authority

The public key retained here is not the authorization
issuance verification key.

The separate issuance public key is retained at:

    ../../../PROVIDER_B/provider_b_issuance_public.pem

The issuance key authenticates provider-issued
authorization artifacts.

The boundary-signing key authenticates provider-signed
boundary events and is also used for verification of
signed file-delivery manifests at the receiving endpoint.

These functions remain cryptographically distinct
through their respective keys and signature domains.

## Authority Boundary

Possession of this public key does not permit the
association recorder to:

- originate provider authorization;
- enlarge existing authorization;
- consume provider authorization;
- authorize file access;
- execute provider operations;
- generate authentic Provider B boundary signatures;
- override provider execution decisions.

The recorder observes and authenticates submitted
boundary-event representations.

It does not participate in the provider's authorization
or execution decision.

## Trust Limitations

Successful signature verification establishes that a
signed event is consistent with the registered public
key and the verified event representation.

It does not independently establish that every claim
inside the signed event corresponds to an actual
external effect.

The trust anchor does not independently establish
protection against:

- privileged modification of the provider registry;
- replacement of the recorder trust configuration;
- compromise of the corresponding signing key;
- suppression of boundary-event submissions;
- complete replacement of historical evidence.

Those conditions require separate validation.

This directory contains laboratory cryptographic
material and is not a production trust store.
