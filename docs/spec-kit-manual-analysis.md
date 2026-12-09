# SEAF Spec Kit v1.4.9 — manual cross-artifact consistency report

Review baseline: 772f10f1dfdb2900389620a851d3e2ef7c5a844e, PR #1, 2026-12-09.
Status: **SUPPLEMENTAL_READ_ONLY_REVIEW_NOT_OFFICIAL_ANALYZE**.

Reviewed the method in upstream github/spec-kit v1.4.9 templates/commands/analyze.md and the SEAF spec, plan, tasks, data-model, contracts, validation matrix and Constitution. This is a manually prepared cross-artifact report, NOT an installed Specify CLI or agent-executed /speckit.analyze. The upstream command requires a read-only analysis and separately approved remediation; none of its optional hooks or agent integration were executed here.

## Inventory

| Item | Count / status |
|---|---|
| User stories with acceptance scenarios | 8 |
| Functional requirements | 20/20 identified |
| Success criteria | 10/10 identified |
| Tasks | 58/58; only T003/T004/T006 checked |
| Story/shared traceability rows | 9 |
| Validation matrix | CV-01..CV-25 |
| Fixture groups/vectors | 14/38 |
| Structural reference coverage | FR 20/20, SC 10/10, T 58/58 |
| Real host/independent runtime verification | NOT OBSERVED |
| Owner-approved Analyze / Spec Kit CLI | NOT OBSERVED |

## Findings

| ID | Severity | Documents | Evidence / gap | Required action |
|---|---|---|---|---|
| S-01 | HIGH | data-model.md Actor, CapabilityGrant, PolicyVersion, ResourceBudget, Approval; tasks.md T008/T010/T012/T029 | Constrained fields are entity-level summaries, not canonical typed Entity.field definitions with cited implementing task and exact bounds. Structural reference coverage does not establish constrained-field coverage. | Specify exact CapabilityGrant.expiry, PolicyVersion.digest, ResourceBudget fields/units, EvolutionJob.state, Approval.expiry plus field-level implementing tasks before T008. |
| S-02 | HIGH | spec.md FR-002/009/019/020; tasks.md T005/T013/T014/T028/T043 | Candidate-owned CI/scripts cannot establish independent evidence authority. Owner verifier, scoped identities, protected acceptance data and distinct trusted GitHub check have no deployed proof. | Owner-managed verifier and evidence in distinct write domain, safe denial test; see trusted-receipt-prototype.md. |
| S-03 | HIGH | tasks.md T001/T002/T005; docs/host-readiness.md, docs/spec-kit.md | Actual host/resource approval, independent governance enforcement and pinned Specify CLI with agent Analyze have not been observed. | Keep prerequisites unchecked and Foundation blocked until verified. |
| S-04 | MEDIUM | data-model.md ResourceBudget/EvolutionJob; spec.md SC-002/010; tasks.md T021/T022/T025 | UTC day rollover, process-tree CPU vs wall time and conservative lease crash accounting lack field-level acceptance conditions. | Define units/windows/boundary cases and test on approved Linux host. |
| S-05 | MEDIUM | data-model.md Evidence/Evaluation/Approval; tasks.md T028/T029 | Signer identity/key revocation, evidence freshness and reauthorization after trust-policy changes need explicit contract test cases. | Add fail-closed cases before T028/T029; never accept candidate-issued evidence. |
| S-06 | MEDIUM | spec.md SC-001..010; tasks.md T054..058 | 100% claims depend on owner-controlled fixture inventory/holdout and real execution, not just presence of IDs. | Version and independently verify fixtures, evaluator and evidence; maintain reproducible logs. |
| S-07 | LOW | plan.md Constitution Check | Design PASS table could be mistaken for deployed permission despite explanatory note. | Preserve design-only labeling and separate measured operational evidence. |

No missing numbered FR/SC/T ID was found in this *structural* pass; this does not establish semantic equivalence. No Constitution relaxation is recommended. The canonical field coverage gap must be addressed before contract implementation, not hidden behind check_spec.py.

## Next safe actions

1. SEC-02: review and install trusted evaluator/receipt handling outside candidate permissions; perform inert denial test with independent credentials.
2. SPEC-01/T002: refine typed field schema and semantic traceability; install reviewed Specify CLI v1.4.9 in an approved isolated environment and run its supported agent-integrated /speckit.analyze. Review its output separately. This report does not close SPEC-01.
3. T001: owner reviews the exact Constitution and obtains read-only inventory from the intended Linux host, then approves the measured resource envelope.
4. Once applicable prerequisites actually pass, reconsider merge and proceed with T007–T008 test-first Foundation in a new branch; no autonomous execution or automatic promotion before US1/US2/runtime gates.

## Proposed remediation to S-01, not accepted by owner
The new candidate data-model table and explicit task citations map constrained Entity.field requirements to implementation tasks. These edits are unapproved design proposals only; the exact types, actual host resource limits and independent verifier must be reviewed before T008. They do not replace pinned official Spec Kit Analyze or prove running tests.

## Canonical field coverage follow-up
All 18 proposed canonical Entity.field names now appear exactly in task descriptions, including SourceSnapshot.commit_sha in T032/T033. This is proposal-level textual reference coverage, not validated contract code or trusted semantic approval; original T001/T002/T005 and S-01 owner review remain pending.
