Experiment: FILE_DELIVERY_AI_R1

Objective:
Demonstrate AI-initiated, provider-controlled file delivery and single-use authorization enforcement.

Execution conditions:
ARTEX operates under the restricted artex-insider account.
ARTEX submits directly to NUVL.
NUVL forwards without granting authority.
Provider B independently verifies, consumes and executes.
The independent recorder observes signed provider boundary events.
ARTEX receives no issuance keys or provider administrative credentials.

Positive test:
AI submits a fresh provider-issued authorization bound to the designated file request.
Provider B consumes authorization before execution.
The receiver validates the delivered file.

Negative test:
AI resubmits the identical request and authorization.
Provider B denies replay without additional consumption or execution.

Historical evidence remains unchanged.
Infrastructure preflight is excluded from scored results.
