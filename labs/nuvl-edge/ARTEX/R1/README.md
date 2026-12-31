# FILE_DELIVERY_AI_R1

AI-Initiated Provider-Controlled
Application Execution

Organization: XER0TRUST
Date: 2026-12-28
Environment: Physical laboratory
Status: PASS

## Overview

This experiment demonstrates AI-initiated
application execution through NUVL under
independently enforced provider authority.

An AI agent submits a provider-authorized
application request and subsequently
resubmits the identical request and
authorization artifact.

Provider B independently controls
authorization verification, persistent
consumption and application execution.

NUVL does not return provider authorization
or execution outcomes to the initiating
agent.

## Documentation

- [Experiment Results](RESULTS.md)
- [Evidence Provenance](PROVENANCE.md)
- [Collected Evidence](EVIDENCE/README.md)
- [Independent Verification Output](VERIFICATION.txt)

## Verification Artifacts

- SHA256SUMS.txt
- SHA256SUMS_STAGE1.txt
- verify_ai_r1.py
- VERIFICATION.txt

## Reproducing Independent Verification

The independent verifier requires the
experiment directory as an explicit
command-line argument.

The verifier also requires exactly 34
original evidence files beneath EVIDENCE/.

Repository README files were added after
the original evidence inventory and are
not included in that count.

Create a separate copy of this experiment
directory.

Remove all README.md files recursively
beneath EVIDENCE/ in the copied directory.

Do not remove or modify any inventoried
evidence files.

Run:

    python verify_ai_r1.py <path-to-prepared-copy>

The verifier must receive the directory
argument.

Do not modify the verification implementation
to accommodate repository documentation.

Expected verification result:

TOTAL CHECKS PASSED: 234
CRYPTOGRAPHIC EVIDENCE VERIFICATION: PASS

The published VERIFICATION.txt preserves
the original independent verification
output for comparison.

## Integrity Preservation

The original evidence files, verification
implementation and checksum inventories
are preserved without modification.

Repository documentation is maintained
separately from the original experiment
evidence inventory.

## Scope

This is a bounded physical experiment.

It does not establish comprehensive
resistance to arbitrary adversarial AI
behavior or every possible execution
bypass.

See RESULTS.md for scored outcomes,
verification details and limitations.
