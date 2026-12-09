# SEC-02 — Offline signed review receipt prototype

Status: **CANDIDATE_PROPOSAL_ONLY**. This is an L2 review artifact and must not be used for merge, release, permission grant, sandbox admission or autonomous evolution.

## Trust boundary

The script at scripts/trusted_receipt_review.py is a deliberately read-only, offline receipt integrity checker. It imports Python standard library plus a separately reviewed cryptography Ed25519 implementation. It does not read GitHub tokens, execute candidate code, sign anything, contact GitHub, publish check runs, modify files, approve PRs, or merge/deploy.

It validates a canonical JSON statement signed using an owner-controlled Ed25519 private key, verifying exact PR HEAD/base, repository, policy/evaluator/fixtures/evidence SHA-256, four successful GitHub Actions checks bound to application ID 15368, bounded issue/expiry interval, and exact decision. Synthetic tests generate disposable private keys in memory; no signing key is committed. Candidate-controlled checks remain advisory.

**Critical limitation:** This script is committed in a candidate branch. It is NOT an independent trusted verifier. An attacker controlling that branch can change this script/tests or self-assert evidence. To establish SEC-02 the owner must separately review and pin the exact bytes, then deploy them in an owner-controlled repository/service outside candidate write access; independently review the cryptography dependency (tested with 46.0.4), protect signing keys, verifier, policy, fixtures, evidence and logs. The linked development GitHub identity still has admin access, so privilege separation is not proven. Signing does not establish semantic correctness, OS isolation, key rotation, or effective GitHub rule enforcement.

## Synthetic developer test

Run only in a nonprivileged isolated environment with reviewed pinned dependencies:

    python3 -m unittest discover -s scripts/tests -p test_trusted_receipt_review.py -v

Observed before push: **20/20 synthetic tests PASS** including forged signature, changed HEAD/base, policy/evaluator/fixture/evidence digest mismatch, missing/failed/unpinned status checks, expired/future receipt, duplicate checks, unexpected fields and alternative signing key. These tests were not added to the mandatory CI workflow and are NOT an operational gate.

## Owner-controlled deployment requirements (NOT executed)

1. Separate human owner/admin, scoped developer, verifier and Worker credentials. Revoke or isolate broad admin rights on the developer identity. Never share private signing keys/tokens with the agent, repository, PR, runner or chat.
2. Review/pin a copy of verifier plus its dependency closure outside candidate write scope. Protect actual evaluator/holdout fixtures, trusted policy, signing key, evidence store and backups in that independently administered domain. The public key is read-only trusted configuration; a candidate must not replace it.
3. Generate the signing key privately in the owner environment; publish only the public key; define key rotation/revocation and expiration. Do not use ephemeral synthetic test keys. A trusted independent evaluator must first verify exact source, check-run origin, semantic acceptance and baseline/policy/evaluator/dataset digests.
4. Record signed evidence bound to exact candidate HEAD/base, reviewed input/evaluator/fixtures/policy digests, expiry, and owner decision. Independently store the receipt and evidence, beyond candidate write scope.
5. Run the pinned verifier against that owner-controlled directory outside the candidate checkout. A success message SIGNED_RECEIPT_INTEGRITY_VALID_NOT_MERGE_AUTHORIZATION proves only signature/binding consistency, not authority to merge. Any missing or invalid binding fails closed.
6. Register an **additional distinct trusted GitHub App status check** as required on main once independently deployed. Do not let a candidate workflow publish it. Test with inert acceptance-data changes and missing/rejected signatures; confirm GitHub actually denies promotion. No candidate code in privileged pull_request_target; no production secrets in PR CI.

Do not close SEC-02/T005, change main Ruleset or enable runtime based solely on this proposal. Host acceptance T001 and official pinned Spec Kit integration T002 remain separate prerequisites.
