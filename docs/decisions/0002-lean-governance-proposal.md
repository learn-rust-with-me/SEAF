# ADR-0002 — Solo Development / Lean Governance (proposal)

Status: PROPOSED; owner requested this direction in chat; exact revision acceptance and applicable existing gates remain required.
Baseline: a1d275f138825c4a924376c3780c2bb6acd6c488; PR #1. Supersession of ADR-0001 is proposed only for routine development process, not security controls.

## Decision
Use one human owner, milestone-level review, small feature branches and concise Spec Kit artifacts. AI review remains advisory. Separate preparatory design work from operational admission. Permit reviewable inert contract design and test drafts in isolated development branches; actual Foundation implementation/acceptance remains subject to applicable existing prerequisites until a separately reviewed governance revision takes effect. No gate is deemed passed or removed by this proposal.

## Non-negotiable boundaries
Retain all seven Constitution principles, required GitHub checks and rules, independent trust domain, scoped credentials, deny-by-default, sandbox, hard resource limits, stop/revocation, evidence integrity and owner-only merge/release. Do not grant Worker or development agent new authority. Host readiness, independent verification and official Spec Kit evidence remain open; preparation is not runtime authorization.

## Proposed sequencing
1. T007/T008: pure typed contracts and test-first design; no operational API.
2. T009/T010: SQLite ledger and recovery design.
3. T011/T014: control-plane interfaces; independent trust boundary unchanged.
4. T015/T025: verify actual sandbox, resource accounting and emergency stop.
5. T026/T031: application fixture MVP only after applicable gates.
6. Later self-evolution only after independent verification and required security acceptance.

## Acceptance and rollback
Owner reviews exact revision, reconciles Constitution/ROADMAP/tasks through separate approved changes, verifies mandatory CI and records L2 decision. Existing T001/T002/T005 and SEC-02/SPEC-01 remain open. Rollback: abandon this proposal branch; no runtime or settings were changed.
