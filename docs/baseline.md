# Bootstrap v0.1.0 — baseline

Date: 2026-12-09. Work requested: continue Phase 1 on PR #1, not deploy or merge.

- Repository: learn-rust-with-me/SEAF, branch 001-governed-evolution-platform.
- Initial main: 6e44637e29e1b830aa0b3d4a087be7075281b3b7.
- Reviewed specification baseline: ba2cce7ad7f656b05e1da06582afa5f54edb2b89.
- Rust 1.99.0 verified at https://github.com/rust-lang/rust/blob/1.99.0/src/version; edition 2024, no third-party application dependencies.
- Spec Kit v1.4.9 verified at https://github.com/github/spec-kit/blob/v1.4.9/pyproject.toml; templates copied with Git blob identities and MIT license. CLI installation/analyze pending.
- Current development container: Linux x86_64; no rustc/cargo/specify, DNS to GitHub unavailable. Not the deployment host.
- Deployment reference (not measured): Linux CPU-only, 16 GiB RAM, worker budget 2 CPU equivalents / 4 GiB RAM / 20 GiB disk / 30 minutes per job / 4 CPU-core-hours per day, one worker, zero API budget until approved.
- Exact host, cgroup controllers, quota, KVM, provider/data policy, independent admin identity and constitution approval remain pending. No runtime capability enabled.

## Phase 1 scope
Create eight scaffold crates matching plan, dependency-free read-only CLI, three fail-closed placeholder binaries, pinned build and defensive checks on GitHub-hosted runners. No execution engine, provider connection, networking, self-update, external-source import, release or permission grants. A source path is not a security boundary. Placeholder refusal is not proof of the future sandbox or Supervisor.

## Status
T001 baseline recorded; deployment host and final approvals pending. T002 templates pinned, CLI pending. T003 scaffold and genuine Cargo.lock produced by Cargo 1.99.0; SHA-256 independently matched, eight bootstrap tests passed. T004 and T006 complete for the verified CI baseline efe72ea; see bootstrap-evidence.md. T005 governance documented, rule enforcement unverified. T003/T004/T006 complete; T001/T002/T005 remain open.

## CI incident follow-up
Run 48233441714: specification, Rust build/tests and secret scanning passed; dependency security failed due to the old Cargo Deny parser rejecting CVSS 4.0. Candidate remediation pins Cargo Deny 0.22.3; no gate disabled. See bootstrap-evidence.md. Full baseline CI subsequently passed in run 48244643313. Administrative approval and host evidence remain pending. See host-readiness.md.

## Solo governance migration (proposed)
Owner requested Lightweight Solo Developer Governance. See ADR-0001 and docs/github-governance.md. Same human may review ordinary changes and administer separated trusted components; runtime/admin/verification authority remains independent from AI/Worker. Exact constitution amendment, Ruleset enforcement and privilege separation remain pending (T005/T001), as does T002. No resource limits, task completion or runtime permissions changed.
