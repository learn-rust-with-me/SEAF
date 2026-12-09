# SEAF — Owner acceptance checkpoint / external actions

**Evidence snapshot:** 2026-12-09; PR [#1](https://github.com/learn-rust-with-me/SEAF/pull/1), candidate HEAD `8c23b813e55f691d50836c78280eda19d183a7cf`, base main `6e44637e29e1b830aa0b3d4a087be7075281b3b7`. **L2 status: BLOCKED / NOT MERGED**. This is a preparatory handoff, not a trusted approval or release record.

## Verified by connected GitHub read-only APIs

- [Active RULEEE #29085338](https://github.com/learn-rust-with-me/SEAF/rules/29085338): protects default branch; required Pull Request; four strict GitHub Actions check contexts bound to app ID 15368; conversations must resolve; deletion/non-fast-forward blocked; no bypass actors.
- [Run 48271298801](https://github.com/learn-rust-with-me/SEAF/actions/runs/48271298801): 4/4 mandatory CI jobs SUCCESS at the exact snapshot HEAD.
- PR #1 remains open with two unresolved threads: SEC-02 and SPEC-01. No branch-protection bypass, no merge, no runtime enablement.
- The connected development identity can administer this repository; this is incompatible with claiming independently scoped dev/Worker credentials. No trusted external verifier has been proven.
- GitHub rule-suite audit API returned 403 to this connector; a read-only blocked merge status is not a completed independent authorization test.

## SEC-02 → T005: owner-controlled proof required

1. Create or use separate owner-admin and least-privilege developer identities/app installations. The developer/Worker must not have repository administration, Ruleset, merge, verifier/evidence or private-key privileges. Check this using independent owner credentials, not claims from an AI development session.
2. Owner independently reviews and pins the evaluator, tested policy/fixtures, code and build dependencies in a separate write domain. Existing scripts/trusted_receipt_review.py and related files are *candidate-owned prototypes*, not trusted gates. No private key is allowed in SEAF, PR CI, chats or Agent sessions.
3. Deploy an independently administered validator/check producer; bind approval to candidate HEAD, base, policy/evaluator/fixture/evidence digests, required GitHub check provenance and expiry. Use a distinct trusted GitHub App as required check only **after** actual deployment and owner validation.
4. Run harmless denial fixtures on a disposable test branch/repository under equivalent policy: a candidate edits its own acceptance fixture, supplies forged approval, changes policy digest or lacks checks. Owner observes that the externally controlled verifier cannot be modified or self-certified by development credentials. Never attempt an unauthorized write or force-push against main.
5. Retain read-only Ruleset/CI/PR/review-thread JSON, a log of the denial test, trusted verifier digest and owner L2 decision. Do not resolve SEC-02 merely due CI PASS.

## T001: actual host and owner approval

Run the existing [host-readiness inventory](host-readiness.md) on the intended Linux host using the intended nonprivileged service account. Record sanitized CPU/RAM/disk/backend support, delegated cgroup enforcement, service isolation, backup/recovery and independent kill access. **Do not use GitHub Actions or the ChatGPT container as evidence of deployment-host readiness.** Owner approves the exact Constitution, scope, resource envelope and data/provider policy; AI cannot fill their decision.

## T002: official pinned Specify workflow

The tested authoring container cannot install specify-cli 1.4.9 offline: package missing in cache, registry network unavailable. In an owner-approved isolated environment with network access, review provenance and install `uv tool install 'specify-cli==1.4.9'`, verify version, initialize only in a temporary review directory, then run `/speckit.analyze` in a supported agent integration. Review the exact semantic findings and owner decision. The existing manual analysis and 18 field citations are not official CLI evidence.

## Merge and Foundation

Only after T005/T001/T002 acceptance, SEC-02/SPEC-01 findings addressed, full exact-revision CI and effective review rules satisfied should the owner perform manual PR #1 merge. For Foundation: T007 tests RED → T008 pure Rust types GREEN → T009/T010 SQLite ledger → T011–T014 control-plane skeletons, each with distinct scope/evidence. Real Worker execution remains denied until US1/US2 safety gates (T020/T025) and independent verifier acceptance.

**Hard status:** T005 = PENDING_EXTERNAL_PROOF; T001 = PENDING_REAL_HOST; T002 = PENDING_OFFICIAL_CLI; SEC-02/SPEC-01 = OPEN. Nothing in this document changes the Ruleset, credentials, CI workflow, Constitution or task completion markers.
