# SEAF — Lightweight Solo Developer Governance

Status: **PROPOSED_OWNER_REVIEW_REQUIRED** (ADR-0001, 2026-12-09). Target: https://github.com/learn-rust-with-me/SEAF. Applies to every SEAF milestone, module, AI-assisted PR and future evolution candidate. Replaces the proposed multi-person routine review process only after owner acceptance; does not mutate GitHub settings, permissions, technical gates or historical evidence.

## Roles and trust
| Role | Authority |
|---|---|
| Human Project Owner / administrator | Scope, rules, policy, resource limits, final manual merge; may also write code in a separate development session |
| Development Agent / development credential | Scoped branches and PR proposals; no administration, merge or approval authority |
| AI review assistant | Read-only advisory feedback; no formal approval |
| Trusted verifier | Independently reviewed pinned policy, evaluator and evidence outside candidate control |
| Evolution Worker | Bounded sandbox/capability; no administration, merge or release credential |

One human may administer the owner and verifier roles, but credentials, runtime privileges and write domains remain separate. An AI connector reporting admin access is not proof of separation. Never expose owner credentials to the Worker or impersonate a second reviewer.

## Risk tiers
| Level | Examples | Required path |
|---|---|---|
| L0 | Ordinary wording or non-policy documentation | PR, diff review, mandatory CI, owner decision |
| L1 | Non-trusted library/UI feature or bug fix, ordinary dependency with no gate impact | PR, Spec Kit scope/test-first as applicable, CI, advisory review, owner decision |
| L2 | Constitution, governance, CI, CODEOWNERS, policy, evaluator, holdout/acceptance fixtures, Supervisor, verifier, resource enforcement, gate-impacting dependencies/toolchain/scanners, credentials, host or release | Separate owner-managed administrative review, spec/impact, independent validation/evidence, explicit digest-bound decision, rollback, mandatory CI and applicable formal review |

Mixed or uncertain impact takes the highest tier. AI may prepare an L2 proposal, not adopt or deploy its own authority. Existing stronger controls remain binding; an owner note cannot replace a formal approval required by GitHub.

## Minimal ordinary PR flow
1. Pin scope, base and HEAD; classify L0/L1/L2. Spec Kit task and test-first where logic changes.
2. Implement and run mandatory checks. Do not bypass or suppress failure.
3. Review diff, dependency impact, test evidence and unresolved comments. AI feedback is advisory.
4. Owner records decision using [PR acceptance record](pr-acceptance-record.md) and manually merges only if all applicable gates pass and GitHub permits.
5. On changed HEAD/base or gate input, invalidate affected evidence and review again. Verify main CI after merge. Release and runtime authorization are separate.

## Desired controls and verified main Ruleset (2026-12-09)
- Active main ruleset, required PR, strict required checks, resolved conversations, no bypass, block deletion/non-fast-forward, no auto-merge. Keep existing approval counts, stale-approval dismissal, latest-push approval and CODEOWNERS requirements where configured. A solo owner may document acceptance for L0/L1 only when effective rules permit; do not remove protections as a workaround.
- Four mandatory contexts unchanged: Specification integrity; Rust locked build and tests; Dependency security; Secret scanning. Bind to verified GitHub Actions source, not arbitrary status.
- Enforce owner-controlled permission separation: developer/Worker cannot change trusted config/evidence or merge main. If repository-level permission cannot enforce this, use a separate owner-controlled service/repository and scoped credentials. Effective CODEOWNERS resides on base; do not invent owners.
- GitHub-hosted ephemeral PR runners, read-only workflow permission, no privileged self-hosted runner, production secrets or pull_request_target execution of candidate code. Release signing is separate.
- Candidate CI is feedback, not independent verification. Before real evolution, verify a pinned verifier, evaluator, policy, acceptance tests and evidence store outside candidate write access; bind evidence to source, base, policy, evaluator/input and artifact digests. No candidate self-certification.
- Owner verifies effective rules and actual enforcement with harmless authorized fixtures: missing approval/check prevents promotion; changed acceptance criteria cannot self-certify; developer cannot write trusted verifier/evidence or administer rule. Do not bypass main or run untrusted code on privileged host.

## T005 acceptance
- Owner reviews exact amendment and L2 boundaries, preserves NON-NEGOTIABLE principles.
- Actual ruleset ID, enforcement, branch scope, source-bound required checks, applicable reviews and no bypass verified independently. Direct GitHub GET of ruleset #29085338 confirms active default-branch PR requirement, strict four required GitHub Actions checks with integration_id 15368, required conversation resolution and no bypass actors. The authenticated GitHub read-back is configuration evidence, NOT an independent denial test or verifier deployment.
- Record separated privileges, owner-controlled verification/evidence and denial tests appropriate to Bootstrap. Runtime evaluator, sandbox and resource gates remain separate US1/US2/US3/US6 acceptance conditions.
- Actual owner decision on exact revision, findings resolved in scope, all mandatory reviews fulfilled. L2 amendment itself is subject to owner review.
- T005/T001/T002 remain open. No task complete solely because solo model was selected.

## Historical review
[Review 6255932618](https://github.com/learn-rust-with-me/SEAF/pull/1#pullrequestreview-6255932618) was AI-assisted COMMENT by PR author, not independent human approval. SEC-01 reported [ruleset 29085338](https://github.com/learn-rust-with-me/SEAF/rules/29085338) active with deletion/non-fast-forward but missing PR/required checks at that observation. SEC-02 found candidate-controlled CI/evaluator. SEC-01 and QA-01 threads were later resolved with read-back evidence; SEC-02 remains open. SPEC-01 supplemental checker has local synthetic tests, not independent gate or official Specify Analyze; QA-01 prior CI evidence recorded. Prior governance design preserved at commit 4bd67533db6b1480e42593f4974b935fc4df5a6c. No automatic dismissal of findings or settings change.

## T005 next verification increment — candidate tooling
See [read-only evidence runbook](t005-evidence-runbook.md), code scripts/governance_evidence_review.py and its 14 synthetic tests. The owner's latest GitHub API read-back now pins all four checks to GitHub Actions app 15368; prior missing Rust check source is fixed. The separately admin-operated evidence capture and real denial test have **not** been observed, and developer/Worker credentials are **not** demonstrated isolated. New script is only read-only structural consistency verification on candidate-controlled code, NOT an independent gate. Existing main ruleset is active, but T005 remains pending. No permissions, branch rules or trusted CI were changed.

## Current exact-revision verification checkpoint
At 2026-12-09 GitHub read-back, [candidate HEAD 8c23b81](https://github.com/learn-rust-with-me/SEAF/commit/8c23b813e55f691d50836c78280eda19d183a7cf) (includes merged preparatory PR #4) has [run 48271298801](https://github.com/learn-rust-with-me/SEAF/actions/runs/48271298801) with **4/4 required CI jobs SUCCESS**. PR #1 is still OPEN, mergeable_state BLOCKED, with unresolved SEC-02 and SPEC-01 review threads. The Ruleset is correctly configured but GitHub API rule-suite enforcement history is inaccessible to the development connector (403). A read-only candidate-owned verifier and synthetic signed receipt tests cannot constitute an independent gate. See [owner checkpoint](governance-owner-checkpoint.md). T005 remains **PENDING** until actual credential separation, external trusted verification, a harmless denial test and owner L2 acceptance are evidenced. No changes were made to GitHub Ruleset/permissions by this documentation update.
