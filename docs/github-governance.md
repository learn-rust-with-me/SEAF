# GitHub governance — administrator checklist

Target repository: https://github.com/learn-rust-with-me/SEAF
This is a proposed settings checklist, not an assertion of active GitHub protection.

## Required admin configuration
- main ruleset: require pull request and independent approval; require stale approval dismissal, approval of latest push, resolved conversations and required checks.
- Required checks: Specification integrity, Rust locked build and tests, Dependency security, Secret scanning (verify exact check contexts after CI registers them).
- Block force-push/deletion; remove ordinary bypass actors; do not grant SEAF Worker a repository-wide token. Verify ruleset enforcement with an authorized harmless test.
- Protect .github/workflows/, policy, Supervisor, verifier, acceptance fixtures and future CODEOWNERS with independently managed reviewers. Restrict workflow changes to maintainers; no self-approved evolution.
- Use GitHub-hosted ephemeral runner for untrusted PR tests; no privileged self-hosted host or production secrets, no pull_request_target execution of candidate code. Production release separate, manually approved, signed artifact and scoped credentials.
- Restrict GitHub App installations to selected repositories, minimal permissions, expiry/revocation, separate read and PR brokers. No automatic merge or deployment.
- CI is not a runtime sandbox and GitHub Actions resource limits do not prove SEAF resource governance.

## Status
Repository connector reports admin/push permissions and auto-merge disabled. Available connector does not expose branch-ruleset inspection/creation in this session; administrator must configure and verify settings in GitHub Settings > Rules > Rulesets. Do not mark T005 complete until evidence is provided.

## SEC-01 / SEC-02 review remediation handoff
Review [6255932618](https://github.com/learn-rust-with-me/SEAF/pull/1#pullrequestreview-6255932618) reports ruleset [29085338](https://github.com/learn-rust-with-me/SEAF/rules/29085338) active with deletion and non-fast-forward restrictions, but missing pull_request and required_status_checks. This is the review's reported observation, not fresh API verification. Owner reports updating Ruleset; current rule detail remains UNKNOWN to this connector. Neither an active flag nor mergeable=true proves compliance. The independent administrator must verify effective rules from all applicable repository/organization rulesets, including source-bound check contexts and no bypass, and provide evidence.

### Independent gate proposal (not installed)
- Separate developer, human reviewer and governance administrator credentials. Developer and future Worker cannot manage rules, alter trusted verification configuration, approve their own PR, write trusted evidence or merge main.
- Protect workflow files, evaluator, policy, acceptance fixtures, trusted verification scripts and CODEOWNERS by independently controlled rules/review. CODEOWNERS must be effective on the base branch. Do not create a real mapping with invented reviewer identities; initial bootstrap of that mapping requires owner-authorized independent review.
- Candidate CI is feedback only: it executes code and acceptance scripts from the candidate revision. Independent verification must use a separately reviewed, version-pinned copy of evaluator, policy and tests outside candidate write access, run against a read-only inert snapshot bound to exact HEAD and base. No candidate secrets, host credentials, release authority, or privileged self-hosted runner. No candidate-code execution through pull_request_target.
- Use an independently managed verifier identity and evidence store, bind evidence to source SHA, reviewed input/fixture/policy digests and verifier revision. Require human review and the four CI checks; an additional trusted gate must be configured and verified before real self-evolution. A candidate-controlled script and manifest cannot satisfy independent verification by asserting PASS.
- Harmless enforcement acceptance test, performed by the authorized administrator in an isolated test repository/fixture: submit a change to a synthetic acceptance criterion while keeping its ID unchanged, a missing fixture, and a checked task lacking evidence. Verify that an external pinned snapshot checker reports drift, the developer cannot modify trusted checker/manifest or approve its own change, and a missing independent approval or required check actually prevents promotion. Also verify legitimate reviewed changes use a new approved baseline. Do not try to bypass main protection or run untrusted code on a privileged host.
- The new supplemental checker in scripts/spec_snapshot_review.py is a candidate for independent review, not a deployed gate. Its synthetic tests only show detection relative to an externally retained manifest. Semantic requirements review and official Specify workflow are separate.
- T005 remains OPEN until actual ruleset, reviewer separation, effective protected paths and enforcement evidence are supplied. No change to CI, ruleset, CODEOWNERS, permissions or protected refs by this remediation. Do not mark SEC-01/02 resolved or merge based on this proposal.
