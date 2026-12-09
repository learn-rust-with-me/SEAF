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
