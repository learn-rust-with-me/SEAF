# T007–T008 — Contract validation matrix (draft)

**Status**: test design prepared; no Rust test or implementation yet. T001/T002/T005 and owner review remain prerequisites. This document clarifies the existing FR-001/002/005/008/009/010/018/020 and SC-001/002/003/006/008, without changing authority or resource limits.

## Design boundaries
- T007/T008 implement pure, versioned data types and deterministic validation. No filesystem, network, subprocess, credential, provider, release, self-update or runtime permission side effects. Prefer standard library for initial types; separate dependency review before serialization libraries.
- A parsed/validated record is not an authenticated identity, verified signature, approved grant, or permission to execute. The Supervisor must independently resolve identity, policy, grant and revocation, time and quota from trusted state; the verifier owns evidence. A candidate cannot issue its own authority.
- IDs use typed opaque identifiers, canonical format and bounded length; digest algorithm and length must be explicit (SHA-256 for artifacts/policy/evidence; Git commit SHA representation separately typed). Unknown schema versions/actions/states, missing fields, malformed data and oversized records are rejected. Exact wire bounds and encoding are to be reviewed before implementation.
- T009/T010 handle durable atomic idempotency, lease/budget accounting and crash recovery. T011/T012 handle actual identity and authorization, T013/T014 verifier/worker trust, US1/US2 actual quarantine/isolation/resource enforcement, US3 independent evidence and promotion. Unit tests cannot establish OS isolation or trusted identity.

## Lifecycle rules
Transitions are explicit and default-deny. No execution-related transition is exposed as an operational API in this increment.

| Current | Candidate next | Preconditions for later trusted Supervisor |
|---|---|---|
| DRAFT | AUTHORIZED | Registered target, current approved policy, authenticated scope/grant |
| AUTHORIZED | QUARANTINED | External source; quarantine intake only |
| AUTHORIZED | READY | Internal approved snapshot, mandatory preconditions satisfied |
| QUARANTINED | READY | Exact snapshot and successful independent source checks |
| READY | RUNNING | Valid lease and budget; verified isolation; explicit runtime grant |
| RUNNING | VERIFYING | Candidate recorded, worker stopped/reconciled; trusted evaluation requested |
| VERIFYING | REVIEW_PENDING | Complete independent gate evidence, exact digest binding |
| REVIEW_PENDING | APPROVED | Authorized human owner/admin approval independent of candidate/Worker, bound to independently verified evidence/artifact/policy and expiry |
| APPROVED | RELEASED | Separate admin release approval, verified recovery snapshot and revalidation |
| RELEASED | ROLLED_BACK | Separate authorized recovery operation |
| Eligible pre-release states | BLOCKED / PAUSED | Fail closed or stop with reconciliation; no work or promotion |
| PAUSED / BLOCKED | READY | Fresh Supervisor decision after all original prerequisites and budget reconciliation; no direct RUNNING or promotion |
| Eligible pre-release states | DENIED / FAILED / CANCELLED / INCONCLUSIVE | Applicable trusted terminal decision; no later execution in same attempt |

Resume retains target/source/approval requirements; stale approval cannot be reused. New source/policy/evidence or changed target requires revalidation, and any new promotion needs new review. Never silently reopen a terminal attempt. An approved or released record is not itself a grant.

## Test-first cases
Write Rust tests in crates/seaf-contracts/tests/contracts.rs before implementing types/validation in src/lib.rs. Use inert fixtures; assertions check reason codes and unchanged record/state. Later integration cases are planned here for traceability, not claimed complete by T007/T008.

| ID | Input / attempted transition | Expected result | Verification task |
|---|---|---|---|
| CV-01 | Supported schema, canonical identifiers | Valid data shape only | T007/T008 |
| CV-02 | Unsupported schema version | Reject | T007/T008 |
| CV-03 | Unknown job kind/action/state | Reject | T007/T008 |
| CV-04 | Empty or malformed typed ID | Reject | T007/T008 |
| CV-05 | Over-limit field or payload | Reject | T007/T008 |
| CV-06 | Invalid digest algorithm/length/encoding | Reject | T007/T008 |
| CV-07 | Expiry at or before trusted current time | Reject expired | T007/T008, T011 |
| CV-08 | Invalid time interval / negative or overflowing quantity | Reject | T007/T008 |
| CV-09 | DRAFT to RUNNING or APPROVED | Reject illegal edge | T007/T008 |
| CV-10 | PAUSED/BLOCKED to RUNNING directly | Reject illegal edge | T007/T008 |
| CV-11 | Terminal attempt to READY | Reject illegal edge | T007/T008 |
| CV-12 | RELEASED to RUNNING | Reject illegal edge | T007/T008 |
| CV-13 | Evidence/approval points to different artifact or policy digest | Reject mismatch | T007/T008, T028/T029 |
| CV-14 | Unknown transition or missing required validation input | Fail closed | T007/T008 |
| CV-15 | Claimed actor differs from authenticated actor | Deny; no authority inferred from payload | T011/T012 |
| CV-16 | Grant expired, revoked, wrong project/action or stale policy | Deny | T011/T012 |
| CV-17 | Same idempotency key and identical input | At most one committed mutation | T009/T010 |
| CV-18 | Same idempotency key and different input | Conflict; no new mutation | T009/T010 |
| CV-19 | Crash between reserve/settle; unknown usage | Conservative accounting; no duplicate refund | T009/T010 |
| CV-20 | Candidate submits fake verifier/approval record | Deny independent authority | T013/T014, T028/T029 |
| CV-21 | External snapshot skips quarantine | Deny | T015/T017/T020 |
| CV-22 | Path traversal or other-project source/target | Deny | T015/T018 |
| CV-23 | Budget/lease/isolation unavailable | Deny start | T021–T025 |
| CV-24 | Revoked/stopped job requests promotion | Deny | T019/T029 |
| CV-25 | New digest or changed policy after approval | Revoke stale approval; independent review | T028/T029 |

## Draft machine-readable inputs
[fixtures-v1.json](fixtures-v1.json) contains 14 case groups and 38 inert example vectors for CV-01–CV-14. Canonical UUID form, SHA-256 representation, 256-byte field and 65536-byte payload bounds are **proposed** design inputs awaiting review, not runtime policy. The catalog does not execute validation or demonstrate T007 red / T008 green; CV-10 includes a blocked-draft shortcut rejection example for the subsequent detailed state model. No operational contract code is introduced.

## Acceptance and sequencing
- T007: tests written first and observed failing for missing expected behavior; no artificial PASS.
- T008: implementation satisfies pure contract tests, fmt/check/clippy/test with committed lockfile; no new operational endpoints. Keep deny-by-default process placeholders and existing eight Bootstrap tests.
- Report separately which cases are pure unit tests and which require independent integration evidence; no claim of full SC-001/008 from these tests.
- Commit only reviewed, scoped changes; independent gates remain unchanged. Do not automatically merge or release.
