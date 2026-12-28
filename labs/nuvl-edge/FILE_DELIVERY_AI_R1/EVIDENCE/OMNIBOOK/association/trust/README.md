# Provider Boundary Verification Trust Material

Experiment: FILE_DELIVERY_AI_R1
Date: 2026-12-28

## Purpose

This directory contains the public cryptographic
trust material used by the independent association
recorder to verify Provider B boundary events.

## Contents

### provider_b_public.pem

Ed25519 public key associated with PROVIDER_B.

The parent provider_registry.json identifies this
key using the SHA-256 fingerprint of its raw public
key bytes.

Key identifier:

sha256:d0555d72168b3a0a63ce9bbe002445203f32c4e56ea253ba77442515af7d5fb3

File SHA-256:

6eb0a72b79a76d06874785b6632a758c23ef3ce36a2f4f4a1d501d198c745ea5

## Scope

This public key supports independent verification of provider-signed boundary events.

It does not confer authorization, issuance,
execution or administrative authority.

The corresponding private signing key is not
contained in this directory.

The recorder does not participate in provider authorization or execution decisions.

## Integrity

The original public key is preserved without
modification.

Its file fingerprint is recorded in the experiment manifest and evidence integrity inventories.
