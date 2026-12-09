# Phase 1 Quickstart — implementation and validation

## Current status
Bootstrap workspace scaffold and read-only CLI are present; genuine Cargo.lock is verified and committed; bootstrap tests passed; full baseline CI passed in run 48244643313 (source efe72ea); administrative gates and subsequent-head CI are pending. No runtime or autonomous execution. See [baseline](../../docs/baseline.md) and [evidence](../../docs/bootstrap-evidence.md). Commands below are acceptance steps after corresponding tasks complete.

1. Review Constitution, spec, plan, threat model, tasks and ADR-0001. Owner approves exact governance revision and resource defaults; use the L0/L1/L2 PR acceptance record.
2. Clone authorized branch locally: git clone --branch 001-governed-evolution-platform https://github.com/learn-rust-with-me/SEAF.git
3. See [pinned Spec Kit v1.4.9 setup](../../docs/spec-kit.md). Pin and install only after dependency review and approval. Do not overwrite docs; use version-appropriate command names. Use constitution/specify/plan/tasks/analyze workflows, then implement approved tasks.
4. On authorized Linux test host follow [host readiness](../../docs/host-readiness.md) to inventory cgroup v2 controllers, storage, optional KVM and CPU features. Inventory alone does not establish enforcement. Missing required controls = BLOCKED. Do not execute untrusted source to test setup.
5. Complete T005, then T001, then T002 before starting the Foundation implementation and all T001–T025 before real AI/code execution. Use the committed genuine Cargo.lock and verify: cargo fmt --all -- --check; cargo check --workspace --locked; cargo clippy --workspace --all-targets --locked -- -D warnings; cargo test --workspace --locked. Run security tools and fixture tests specified by tasks.
6. Planned CLI: seaf doctor; seaf project register (admin); seaf job submit --dry-run; seaf status; seaf stop. Only read-only seaf status, --version and --help are scaffolded; all operational commands remain design targets.
7. Run US3 using local inert fixture and mock provider; inspect evidence, budget, approval denial and rollback drill. Only then request scoped repo/provider access.
8. Run US4–US8 independently per tasks; record actual output, commit SHA, logs/evidence digests, host profile, metrics and CI run link. Report BLOCKED for missing prerequisites. Do not merge or deploy automatically.

## Acceptance handover
Admin reviews security controls, successful stop/rollback drills, explicit target allowlist, resource policy, provider data permissions and signed evidence. No genuine workload until US1/US2 gates pass. Branch protection/required checks must be independently verified, not assumed from this document.
