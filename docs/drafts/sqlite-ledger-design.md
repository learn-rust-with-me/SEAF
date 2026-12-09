# T009/T010 — SQLite ledger design draft

Status: design only; no migration, database connection, resource grant, or runtime enforcement implemented. Existing requirements and acceptance fixtures remain unchanged.

## Proposed persistence
- budget_window: immutable scope, UTC day, limit_core_ms; consumed and reserved counters, constrained to nonnegative signed SQLite INTEGER values. Reject values above i64::MAX at persistence boundary, never truncate u64.
- reservation: unique reservation ID, job ID, window ID, reserved quantity, lifecycle (open, settled, reconciliation_required); unique active lease per job.
- idempotency: scope + operation + key unique; bind canonical request digest and immutable outcome. Same digest returns recorded outcome; conflicting digest rejects.
- audit: transaction-linked event references; external anchoring is a later trust-boundary requirement.

## Atomic transaction proposal
Use BEGIN IMMEDIATE for each mutation, foreign keys enabled, checked integer arithmetic, durable commits. Reserve against every applicable budget scope in one transaction. Deny when requested amount exceeds remaining limit or any scope is unavailable. Settle exactly once with independently measured usage. Unknown usage retains full reservation until reconciliation; do not grant new capacity on crash. If actual usage exceeds reserve, account the overrun and block further admissions; enforcement itself is outside this ledger. Do not create a new UTC window from candidate-provided time. Retain earlier windows and reconcile original reservations across rollover. Never move a charge to a new window to reset accounting.

## Draft test plan
| Scenario | Expected observation |
|---|---|
| identical idempotency retry | one mutation, same result |
| conflicting request digest | no mutation |
| concurrent reservations | no oversubscription |
| crash before commit | no partial record |
| crash after commit before response | retry returns durable outcome |
| unknown usage after restart | no refund or new capacity |
| duplicate settlement | no double refund |
| UTC rollover with outstanding lease | previous window preserved; reconcile before fresh admission |
| overflow, negative input, zero reservation | deny; zero actual settled usage only with verified measurement |
| overrun | actual usage recorded, further admission blocked |

Open decisions: SQLite binding/version and offline dependency provenance, durability settings, exact per-scope accounting and clock semantics, trusted measurement source and recovery protocol. No test execution or task completion claimed. T009/T010 implementation remains gated by applicable prerequisites.
