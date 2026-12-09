# Phase 1 Data Model

Dự kiến lưu transactional metadata trong SQLite; artifact/evidence content-addressed ở miền quản trị. IDs là UUID hoặc digest theo contract; timestamps UTC; immutable snapshots.

| Entity | Fields / relations | Invariants |
|---|---|---|
| Actor | id, role, identity issuer, status | Authenticated; revoked actor denied |
| CapabilityGrant | id, actor_id, project_id, action set, expiry, revoked_at | Bound scope, cannot self-issue |
| PolicyVersion | digest, version, signer, allowed scopes, limits | Immutable, admin-owned |
| Project | id, repo URL, allowed refs, data class, baseline SHA, grant policy | Registered, no arbitrary target |
| HardwareProfile | host id, CPU flags, RAM, backend capabilities, captured_at | No unverified backend claim |
| ResourceBudget | id, job/project/global scope, CPU time, RAM, disk, PID, wall, tokens, cost, consumed, reserved | Atomic reserve/settle, monotonic consumption, nested ceiling |
| SourceSnapshot | id, repo, commit SHA, tree digest, license decision, scan status | Pin exact bytes; missing license blocks import |
| Capability | id, source IDs, paths, method, constraints, evidence | Provenance mandatory; not executable authority |
| IntegrationProposal | id, target, capability IDs, compatibility/license decision, candidate id | Requires independent review |
| EvolutionJob | id, kind, project, grant, policy digest, budget id, state, lease, idempotency key | Finite run; one lease, no restart budget reset |
| Candidate | id, job, parent SHA, diff digest, artifact digest, protected-scope verdict | No mutation of champion |
| ModelConfiguration | id, model/provider/version, prompt/skill/memory digests, data policy | No secrets; immutable version |
| Evaluation | id, candidate, baseline, evaluator version, dataset/hardware digest, metrics, gate verdict | Written by verifier only |
| Evidence | id, digest, evaluator identity, artifact, created_at | Immutable, verified signature as applicable |
| Approval | id, reviewer, target, candidate/artifact digest, policy/evaluator digest, action, expiry | Candidate cannot approve; invalidate on input change |
| ReleaseRecord | id, previous/current artifact digest, migration/snapshot id, health, approval id | Rollback tested before release |
| AuditEvent | id, previous hash, actor, action, target, reason, evidence refs | Append-only externally anchored; no secret plaintext |
| KnowledgeRecord | id, project scope, source/evidence IDs, trust level, outcome | Untrusted content, no authority; transfer requires permission |

## State machine
DRAFT → AUTHORIZED → QUARANTINED (if external source) → READY → RUNNING → VERIFYING → REVIEW_PENDING → APPROVED → RELEASED (admin action only) → ROLLED_BACK if necessary.
Terminal outcomes for an unreleased job attempt: DENIED, FAILED, CANCELLED, INCONCLUSIVE. BLOCKED is non-running and requires explicit re-evaluation by the Supervisor; PAUSED is resumable only through revalidation, reconciliation of usage and a fresh valid lease. ROLLED_BACK is terminal for that release record. RELEASED permits only a separately authorized recovery operation, not a return to execution. Any changed candidate/evidence/policy digest invalidates approval; independent review is required again. Stop/revocation disallows promotion; worker never writes verifier/approval state. The proposed detailed transition tests are in [validation matrix](contracts/validation-matrix.md).

## Persistence / recovery
Transactions reserve budget and lease together; reconcile running jobs after restart; unknown usage conservatively charged until resolved. All mutation endpoints idempotent; no double release or double refund. Store input, evaluator and artifact digest; test crash injection with harmless fixtures.

## Solo governance clarification
One human owner may hold developer and administrator roles; authorization, credentials/session and write domains remain separate. Actor/reviewer are authenticated identities, not claimed strings. AI cannot issue Approval or Evidence on behalf of owner/verifier. Ordinary PR owner review is not runtime Approval, release authorization or independent verifier evidence. L2 remains digest-bound and independently verified. See ADR-0001. No lifecycle or permission change.
