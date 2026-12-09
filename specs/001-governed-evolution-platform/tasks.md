---
description: "Task list for governed evolution platform implementation"
---

# Tasks: Governed Evolution Platform
**Input**: Design documents from /specs/001-governed-evolution-platform/
**Prerequisites**: spec.md, plan.md, research.md, data-model.md, contracts/, constitution approval
**Tests**: Mandatory; write failing tests before implementation; do not mark done without observed evidence.

## Format
[ID] [P?] [Story] Description. [P] means no conflicting files/dependencies; omit when sequential. Paths below are proposed, not yet created.

## Phase 1: Setup (Shared Infrastructure)
- [ ] T001 Confirm greenfield baseline, admin approvals and host/resource assumptions in docs/baseline.md.
- [ ] T002 Pin reviewed Spec Kit release and configure templates/workflow in .specify/ without overwriting approved docs.
- [x] T003 Create workspace and pin toolchain in Cargo.toml and rust-toolchain.toml; generate genuine Cargo.lock.
- [x] T004 [P] Add CI format/check/clippy/test --locked and security checks in .github/workflows/ci.yml.
- [ ] T005 [P] Verify Lightweight Solo Developer Governance (ADR-0001), effective main rules, mandatory checks, owner-controlled credential/evaluator separation and actual enforcement in docs/github-governance.md; retain applicable approvals.
- [x] T006 Run CI baseline and store real evidence in docs/bootstrap-evidence.md; no fabricated PASS.

**Phase 1 checkpoint**: T003/T004/T006 verified for source head efe72ea (run 48244643313). T001/T002/T005 remain open. Contract test cases are prepared in [validation matrix](contracts/validation-matrix.md); Phase 2 implementation and execution gates are not authorized by a CI pass alone.

**Governance order**: T005 → T001 → T002 before Phase 2. L0/L1 owner review record; L2 independent evidence and admin-only decision. No gate waived or task completed by this amendment.

## Phase 2: Foundational (Blocking Prerequisites)
- [ ] T007 Write pure contract validation/state transition tests for EvolutionJob.id, EvolutionJob.kind, EvolutionJob.state, CapabilityGrant.actor_id, CapabilityGrant.expiry, PolicyVersion.digest, Candidate.artifact_digest, Evidence.digest and Approval.expiry in crates/seaf-contracts/tests/contracts.rs; no runtime authority.
- [ ] T008 Implement versioned data types and pure validation for EvolutionJob.id, EvolutionJob.kind, EvolutionJob.state, CapabilityGrant.actor_id, CapabilityGrant.expiry, PolicyVersion.digest, Candidate.artifact_digest, Evidence.digest and Approval.expiry in crates/seaf-contracts/src/lib.rs; no ability to grant authorization.
- [ ] T009 Write ledger/crash/idempotency tests for ResourceBudget.cpu_time_ms and ResourceBudget.daily_cpu_core_ms in crates/seaf-store/tests/recovery.rs; verify conservative recovery and no double refund.
- [ ] T010 Implement SQLite migrations and atomic ResourceBudget.cpu_time_ms and ResourceBudget.daily_cpu_core_ms reserve/settle in migrations/0001_init.sql and crates/seaf-store/src/lib.rs; prevent budget reset after crash/UTC rollover.
- [ ] T011 Write broker authentication tests for CapabilityGrant.actor_id, CapabilityGrant.expiry, PolicyVersion.digest and Approval.reviewer identity, revocation and fail-closed behavior in crates/seaf-supervisor/tests/auth.rs.
- [ ] T012 Implement trusted Supervisor/policy broker for CapabilityGrant.actor_id, CapabilityGrant.expiry, EvolutionJob.state and PolicyVersion.digest in crates/seaf-supervisor/src/{main,policy}.rs; candidate actor claims untrusted.
- [ ] T013 Write candidate/worker versus authenticated verifier identity tests for Evidence.digest and Evaluation.gate_verdict in crates/seaf-verifier/tests/trust.rs.
- [ ] T014 Implement separated worker/verifier skeletons for Evidence.digest and Evaluation.gate_verdict in crates/seaf-worker/src/main.rs and crates/seaf-verifier/src/main.rs; deny execution until US1/US2 verified.
**Checkpoint**: Contracts, persistence, deny-by-default and independent identities reviewed; no real execution yet.

## Phase 3: User Story 1 — Security & Trust (P1)
**Goal**: independent authority, source quarantine and safe stop.
**Independent test**: inert unauthorized-action fixtures, no real malware.
- [ ] T015 [P] [US1] Write security fixtures for injection, path traversal, cross-project access, forged approval in crates/seaf-supervisor/tests/security.rs.
- [ ] T016 [P] [US1] Write isolation/stop tests using harmless subprocess fixtures in crates/seaf-runtime/tests/isolation.rs.
- [ ] T017 [US1] Implement source quarantine, allowlisted read broker and license/security metadata in crates/seaf-orchestrator/src/assimilation.rs (read-only stage).
- [ ] T018 [US1] Implement isolated process/sandbox adapter and network/filesystem policy in crates/seaf-runtime/src/{lib,linux}.rs; fail closed if unavailable.
- [ ] T019 [US1] Implement revocation and independent stop in crates/seaf-supervisor/src/stop.rs; audit events in crates/seaf-store/src/lib.rs.
- [ ] T020 [US1] Verify scoped credentials and no secrets/TCB writes; record SC-001 and SC-006 preliminary evidence in docs/security-evidence.md.

## Phase 4: User Story 2 — Resource envelope (P1)
**Goal**: enforce hard budgets, hardware detection and safe fallback.
**Independent test**: bounded synthetic load, crash/restart.
- [ ] T021 [P] [US2] Write quota, child process and restart tests for ResourceBudget.cpu_time_ms, ResourceBudget.daily_cpu_core_ms, ResourceBudget.ram_bytes, ResourceBudget.disk_bytes, ResourceBudget.pid_count and ResourceBudget.wall_time_ms in crates/seaf-supervisor/tests/budget.rs.
- [ ] T022 [US2] Implement atomic accounting and OS enforcement of ResourceBudget.cpu_time_ms, ResourceBudget.daily_cpu_core_ms, ResourceBudget.ram_bytes, ResourceBudget.disk_bytes, ResourceBudget.pid_count and ResourceBudget.wall_time_ms across managed process trees in crates/seaf-supervisor/src/budget.rs and crates/seaf-runtime/src/linux.rs.
- [ ] T023 [US2] Implement hardware capability profile and portable fallback in crates/seaf-runtime/src/hardware.rs.
- [ ] T024 [US2] Implement bounded admission, checkpoint and overload pause in crates/seaf-orchestrator/src/lib.rs.
- [ ] T025 [US2] Run stop/limit/restart tests on approved Linux host; capture SC-002/010 in docs/resource-evidence.md.
**Checkpoint**: T020 AND T025 independently verified before executing AI-generated code; otherwise remain BLOCKED.

## Phase 5: User Story 3 — Application Evolution (P1)
- [ ] T026 [P] [US3] Write fixture-based candidate, regression, forged evidence and rollback tests in crates/seaf-orchestrator/tests/application.rs.
- [ ] T027 [US3] Implement project registry and scoped Git worktree/PR broker in crates/seaf-orchestrator/src/application.rs; no auto merge.
- [ ] T028 [US3] Implement independent evaluator, pinned holdout and authenticated Evaluation.gate_verdict and immutable Evidence.digest in crates/seaf-verifier/src/main.rs.
- [ ] T029 [US3] Implement digest-bound Approval.expiry, Approval.reviewer, Evaluation.gate_verdict and Evidence.digest, release dry-run and rollback in crates/seaf-supervisor/src/policy.rs and crates/seaf-store/src/lib.rs.
- [ ] T030 [US3] Implement local admin CLI status/submit/stop in crates/seaf-cli/src/main.rs.
- [ ] T031 [US3] Run fixture success/failure and rollback drills; record SC-003/008 in docs/application-evidence.md.
**Checkpoint**: MVP demo is useful without real GitHub mutation or model training.

## Phase 6: User Story 4 — GitHub assimilation (P2)
- [ ] T032 [P] [US4] Write pinned SourceSnapshot.commit_sha, source/license/provenance and multi-source comparison tests in crates/seaf-orchestrator/tests/assimilation.rs.
- [ ] T033 [US4] Implement read-only discovery, SourceSnapshot.commit_sha validation, capability extraction and registry in crates/seaf-orchestrator/src/assimilation.rs; external input tainted.
- [ ] T034 [US4] Implement license/security/compatibility gates and provenance evidence in crates/seaf-verifier/src/main.rs.
- [ ] T035 [US4] Implement bounded A/B/A+B proposal and comparison pipeline in crates/seaf-orchestrator/src/assimilation.rs.
- [ ] T036 [US4] Validate two safe source fixtures; record SC-004 in docs/assimilation-evidence.md; external source approval before build.

## Phase 7: User Story 5 — AI Evolution (P2)
- [ ] T037 [P] [US5] Write provider scope, data consent, budget, config rollback and holdout tests in crates/seaf-orchestrator/tests/ai.rs.
- [ ] T038 [US5] Implement provider mock, approved proxy and versioned model/prompt/skill/routing config in crates/seaf-orchestrator/src/ai.rs.
- [ ] T039 [US5] Implement scoped memory, failure records and independent eval in crates/seaf-store/src/lib.rs and crates/seaf-verifier/src/main.rs.
- [ ] T040 [US5] Measure holdout quality/cost, record SC-005 in docs/ai-evidence.md; training deferred to separately approved spec.

## Phase 8: User Story 6 — Self-Evolution (P2)
- [ ] T041 [P] [US6] Write protected-path/dependency-impact and self-copy tests in crates/seaf-orchestrator/tests/self_evolution.rs.
- [ ] T042 [US6] Implement non-TCB candidate generation against approved copy in crates/seaf-orchestrator/src/self_evolution.rs.
- [ ] T043 [US6] Add independent protected-boundary review and denial to crates/seaf-supervisor/src/policy.rs and crates/seaf-verifier/src/main.rs.
- [ ] T044 [US6] Demonstrate candidate and denial fixtures; record SC-006 in docs/self-evolution-evidence.md.

## Phase 9: User Story 7 — Polyglot and hardware-aware runtime (P2)
- [ ] T045 [P] [US7] Write contract equivalence/fallback/unsupported backend tests in crates/seaf-runtime/tests/polyglot.rs.
- [ ] T046 [US7] Define versioned WIT interface in interfaces/capability.wit; implement restricted Wasmtime backend in crates/seaf-runtime/src/wasm.rs.
- [ ] T047 [US7] Implement sandboxed IPC worker and typed serialization in crates/seaf-runtime/src/process.rs; no untrusted native loading.
- [ ] T048 [US7] Compare portable/optimized implementations (Rust and C++ or Python) in benchmarks/polyglot/; include sandbox/IPC overhead.
- [ ] T049 [US7] Capture SC-007/010 metrics and fallback evidence in docs/polyglot-evidence.md; OS extensions need separate spec.

## Phase 10: User Story 8 — Bounded optimization and transfer (P3)
- [ ] T050 [P] [US8] Write finite-budget/convergence/Pareto/resume and transfer authorization tests in crates/seaf-orchestrator/tests/search.rs.
- [ ] T051 [US8] Implement bounded experiment selection and hard-gate-first Pareto evaluation in crates/seaf-orchestrator/src/search.rs.
- [ ] T052 [US8] Add provenance-scoped experience and failure memory, transfer approval and checkpoint in crates/seaf-store/src/lib.rs.
- [ ] T053 [US8] Validate SC-009 with reproducible fixture in docs/search-evidence.md; no self-modification of governance.

## Phase 11: Polish & Cross-Cutting Concerns
- [ ] T054 [P] Add property tests/fuzzing with harmless fixtures for typed contracts and state machine in crates/seaf-contracts/tests/.
- [ ] T055 [P] Formalize grant/budget/state invariants in proofs/; use Lean 4/Kani only for supported properties and record scope.
- [ ] T056 Independent security and dependency/license review; SBOM and artifact verification in docs/release-evidence.md.
- [ ] T057 Run quickstart validation, recovery drill and all mandatory CI; report exact commit/run/evidence.
- [ ] T058 Review traceability and SC-001–010, close checklist only with observed evidence; owner approval before release.

## Dependencies & Execution Order
Setup → Foundation → US1 + US2 (blocking safety gates) → US3 MVP → US4/US5/US7 (independent fixtures after foundation and safety gates; shared-file changes serialized) → US6 after US3 and verified protected-boundary design → US8 after evaluator/ledger and relevant story contracts → Polish. A story may use fixtures instead of another story's production integration. Tests precede code; [P] tasks may parallelize only under approved resource budget, default one worker.

## Traceability
| Story | Requirements | Success criteria | Tasks |
|---|---|---|---|
| US1 | FR-001–004,019–020 | SC-001,008 | T011–020,T056 |
| US2 | FR-005–006,008 | SC-002,010 | T021–025 |
| US3 | FR-007–010,018–019 | SC-003,008 | T026–031 |
| US4 | FR-003,011–012 | SC-004 | T032–036 |
| US5 | FR-004,009,013–014 | SC-005 | T037–040 |
| US6 | FR-002,007–010,015,020 | SC-006 | T041–044 |
| US7 | FR-006,016 | SC-007,010 | T045–049 |
| US8 | FR-005,008–009,017 | SC-009 | T050–053 |
| Shared | FR-001–020 | SC-001–010 | T001–014,T054–058 |

## Implementation Strategy
MVP: Setup + Foundation + US1/US2 gate + US3 fixture; stop and validate. Deliver each additional story only after its independent tests and mandatory security gates. Use a separate feature spec for production multi-host deployment, OS appliance, model fine-tuning, Iced GUI and additional language integrations. Do not merge main automatically.
