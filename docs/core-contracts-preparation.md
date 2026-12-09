# Core Contracts — preparatory test design

Status: DRAFT, not implementation, not accepted test criteria. Existing validation-matrix.md and fixtures-v1.json remain unchanged and authoritative for the current proposal. No crate or CI changes.

## Proposed API design for T007/T008
Use Rust standard library, private fields, fallible constructors and explicit enums. Separate shape validation from authority. No network, filesystem, subprocess, signing, provider, scheduler or mutable global state.
- JobId: lowercase canonical UUID v4 with correct variant bits.
- Digest: explicit SHA-256 algorithm and 64 lowercase hexadecimal characters; Git IDs are a different type.
- SchemaVersion: accept v1 only; JobKind: app, self, ai, assimilation.
- Bounded text: reject malformed UTF-8, exceed 256 bytes; payload limit 65,536 bytes.
- Expiry: exclusive UTC Unix second boundary with caller-supplied trusted time in later operational integration.
- JobState: model lifecycle labels as data. A structural edge does not authorize transition or mutate records; pause/block resume requires separate trusted revalidation. Never treat candidate-supplied prerequisite flags as authority.
- Evidence/approval digest comparison: pure equality only, never authentication or permission.

## Test-first draft matrix
| Test | Input | Expected shape result | Existing CV |
|---|---|---|---|
| schema_v1 | 1 | valid shape | CV-01 |
| schema_unknown | 0, 2, max integer | reject | CV-02 |
| kind_unknown | empty, uppercase, unknown | reject | CV-03 |
| id_format | wrong length, uppercase, wrong version/variant | reject | CV-04 |
| field_boundary | 256 and 257 UTF-8 bytes, malformed bytes | first accepted, others rejected | CV-05 |
| payload_boundary | 65536 and 65537 bytes | first accepted, second rejected | CV-05 |
| digest_format | wrong length, uppercase, nonhex, wrong algorithm | reject | CV-06 |
| expiry_boundary | now-1, now, now+1 | expired, expired, valid time shape | CV-07 |
| quantity_boundary | negative, overflow, zero per field contract | reject invalid values | CV-08 |
| draft_shortcut | DRAFT -> RUNNING/APPROVED | illegal edge | CV-09 |
| blocked_shortcut | BLOCKED/PAUSED -> RUNNING | illegal edge | CV-10 |
| terminal_reopen | DENIED/FAILED/CANCELLED/INCONCLUSIVE -> READY | illegal edge | CV-11 |
| released_restart | RELEASED -> RUNNING | illegal edge | CV-12 |
| mismatched_digest | distinct artifact/policy digest | mismatch | CV-13 |
| unknown_state | unrecognized variant, missing input | reject | CV-14 |

## Future implementation order
T007: write executable tests in crates/seaf-contracts/tests/contracts.rs and observe actual failure. T008: implement minimal types, run fmt/check/clippy/test with locked dependencies. Retain evidence of exact commits, observed red/green and mandatory checks. Neither is complete. No real transition or authority API; integration and enforcement belong to later separately accepted tasks. Do not start gated implementation on the strength of this draft.
