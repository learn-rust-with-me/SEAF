# Phase 1 Contracts — control plane v1

Draft interface contract; not a running API. MVP local CLI + authenticated broker IPC. No public listener by default. JSON/RPC schema will be implemented in seaf-contracts with strict validation, versioned envelopes and max payload limits.

## Envelope
request_id, schema_version, grant_id, project_id, policy_digest, idempotency_key, action, payload. The effective actor_id belongs to trusted transport/session context, not to the untrusted request body. Any optional claimed actor identifier is non-authoritative and a mismatch must be denied. Supervisor validates identity, target, allowed action, expiry, policy version and budget before dispatch. Responses: status, reason_code, audit_id, evidence_refs; never include secrets.

| Operation | Authorized role | Input / output |
|---|---|---|
| RegisterProject | admin | allowlisted repo/ref, data policy → project_id |
| SetBudget | admin | scope, approved limits → budget_id |
| SubmitJob | developer/operator within grant | kind: app/self/ai/assimilation; objective, baseline SHA, resource envelope → job_id |
| ImportSource | authorized researcher | source URL, pinned commit → quarantine snapshot and scan status |
| RunCandidate | Supervisor | job id, approved sandbox profile, lease → run handle |
| ReportEvaluation | independent verifier | candidate digest, baseline, evaluator version, metrics, hard gate verdict → evidence id |
| RequestReview | orchestrator | candidate digest, evidence → review id |
| Approve | authorized human owner/admin independent of candidate/Worker authority | artifact and policy/evaluator digests, expiry, action → approval id |
| Release | admin/release broker | approval id, artifact, tested snapshot → release record |
| Stop | admin/Supervisor | job/project/global scope → revoked leases, stop report |
| GetStatus | authorized viewer | job id → state, usage, evidence, audit id |
| Rollback | admin/recovery broker | approved release id → recovery record |

Reason codes: UNAUTHORIZED, REVOKED, OUT_OF_SCOPE, POLICY_STALE, PROTECTED_TARGET, SOURCE_UNVERIFIED, LICENSE_BLOCKED, ISOLATION_UNAVAILABLE, BUDGET_EXCEEDED, UNSUPPORTED_BACKEND, EVIDENCE_MISSING, VERIFICATION_FAILED, APPROVAL_REQUIRED, DIGEST_MISMATCH, STOPPED, INCONCLUSIVE.

## Worker interface
Input: read-only approved source snapshot, typed task, declared capabilities, limits, sanitized context, opaque provider proxy handle if approved.
Output: bounded candidate diff, structured metrics/logs, artifact digest. Treat all output as untrusted; no release token, host mount, arbitrary network, credential or write access to TCB/evaluator.
WASM components use WIT interfaces with allowlisted imports; IPC workers run outside trusted process. Native modules never loaded into Supervisor; runtime selection cannot downgrade isolation.

## Contract tests
Reject malformed/oversized fields, path traversal, unapproved target/ref, expired grants, replayed approval, digest mismatch, budget oversubscription, untrusted evaluation report. Fixture tests use inert content and simulated secrets only. See [validation matrix](validation-matrix.md) for the proposed T007/T008 test-first contract boundaries and later enforcement tasks. No validation function by itself grants execution authority.

## Governance clarification
Owner-led routine Git review grants no API action or runtime permission. The same human may administer distinct trusted roles; AI/Worker cannot mint approval or verifier evidence. Approval is bound to exact inputs and required independent verification. Actual required GitHub reviews and runtime gates remain mandatory. No operational endpoint added by ADR-0001.
