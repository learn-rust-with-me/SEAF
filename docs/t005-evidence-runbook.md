# T005 — Read-only Solo Governance verification

**State:** preparatory evidence tool, NOT a production trust gate. The owner supplied GitHub API evidence that the active main Ruleset (29085338) requires PRs, four strict GitHub Actions checks bound to app ID 15368, and review-thread resolution; it disallows bypass, deletion and non-fast-forward. PR #1 still had four unresolved review threads. T001/T002 and trusted verifier separation are unverified.

## Trust boundary

The accompanying scripts/governance_evidence_review.py reads only local JSON files; it has no network, subprocess, credentials, repository writes, API mutation or merge capability. A clean consistency report is not an approval, enforcement test, human acceptance, or independent runtime verifier. Its checked-in version belongs to the candidate PR and must be reviewed and copied into a separately owner-controlled environment before use for administrative evidence. Never expose owner credentials to an Agent, Worker, untrusted runner or repository artifact.

## Capture actual GitHub snapshot (Bash, authenticated gh)

Run in the owner-controlled session, not the candidate runner. Save JSON and capture time outside the candidate checkout. Do not paste tokens in chat or commit evidence containing credentials.

    set -eu
    repo=learn-rust-with-me/SEAF
    pr=1
    head=$(gh pr view "$pr" --repo "$repo" --json headRefOid --jq .headRefOid)
    base=$(gh api "repos/$repo/pulls/$pr" --jq '.base.sha')
    mkdir -p seaf-t005-evidence
    cd seaf-t005-evidence
    gh api "repos/$repo/rulesets/29085338" > ruleset.json
    gh api "repos/$repo/rules/branches/main" > effective.json
    gh api "repos/$repo/commits/$head/check-runs?per_page=100" > checks.json
    gh api "repos/$repo/pulls/$pr" > pr.json
    gh api graphql -f query='query { repository(owner:"learn-rust-with-me",name:"SEAF") { pullRequest(number:1) { reviewThreads(first:100) { nodes { isResolved } pageInfo { hasNextPage } } } } }' > threads.json
    python3 /path/to/owner-reviewed/governance_evidence_review.py \
      --ruleset ruleset.json --effective effective.json --checks checks.json \
      --pr pr.json --threads threads.json --head "$head" --base "$base"

The script rejects mismatched HEAD/base, missing/unpinned check contexts, unknown or bypassable rules, incomplete response pagination, failed check runs, unverified GitHub Actions origin, and unresolved review threads. If more than 100 check runs or review threads exist, collect every page separately and extend the verifier rather than trusting truncated input.

## Observe branch enforcement without risking main

    gh pr view 1 --repo learn-rust-with-me/SEAF \
      --json mergeStateStatus,reviewDecision,statusCheckRollup

Record GitHub's actual disabled merge UI and reported merge state with unresolved conversations; distinguish which rule is blocking versus unrelated blockers. Do NOT attempt a real merge or forbidden write to main as a test. For stronger proof, the owner can create an equivalent Ruleset on a disposable test repository/branch and use harmless PR fixtures with missing checks and unresolved conversations. Observe that merging is blocked without invoking merge; export settings, SHA, screenshot/log and timestamp. A test-branch rule only tests its mechanism, not the effective configuration of main.

## Separately controlled trusted verifier — required SEC-02 work

- Owner maintains developer, privileged admin and verifier credentials in separate sessions/scopes. Existing connected development identity has admin permission; separation is not yet proven.
- Keep evaluator, approved test/acceptance fixtures, policy digest, evidence and secrets outside any candidate/Worker write permission. Do not promote the candidate-owned script to the trusted gate by merely running it in CI.
- Bind trusted evidence to exact PR HEAD/base, reviewed policy/evaluator/input digest and trusted verifier version; do not accept candidate-issued approval or evidence.
- Verify with harmless test that Worker/developer cannot modify trusted gate or issue approval. Owner manual merge, release and host decisions remain separate. Fail closed when evidence or privileges cannot be verified.

## Acceptance and tests

Local synthetic unit tests: run 'python3 -m unittest discover -s scripts/tests -p test_governance_evidence_review.py -v'. Observed 14/14 pass before commit, covering wrong source/HEAD, failing CI, missing effective rule, unresolved threads, bypass and pagination. This supplemental suite is **not added to required CI** and proves no real GitHub enforcement. Reports from this script always require external owner acceptance.

T005 still OPEN pending live enforcement evidence and trusted domain separation; T001 actual host/resource plus owner approval and T002 reviewed pinned Spec Kit CLI/analyze remain OPEN. Do not merge PR #1, start Foundation, self-modify governance or enable autonomous execution until applicable gates are accepted.
