# Bootstrap v0.1.0 evidence

Status: **AWAITING_FINAL_CI_AND_ADMIN_REVIEW**. Local environment has no Rust/Cargo/Specify; build and test evidence originates from GitHub Actions.

## Specification baseline
- PR #1 open, draft; main remains 6e44637e29e1b830aa0b3d4a087be7075281b3b7.
- Specification baseline ba2cce7ad7f656b05e1da06582afa5f54edb2b89: 13 documents, 8 user stories, 20 FR, 10 SC, 58 sequential tasks.
- Spec Kit v1.4.9: five templates and license match upstream Git blob IDs. CLI not installed/run.

## Verified bootstrap build
- Source: ae6a7e19a70c11e03e1922564ac78fc939bee555.
- Workflow: https://github.com/learn-rust-with-me/SEAF/actions/runs/48233255668 — job 148062044462, SUCCESS.
- Rustc 1.99.0 (b940084d7 2026-09-28); Cargo 1.99.0 (5f94df478 2026-08-27).
- cargo generate-lockfile --offline: PASS; fmt, check --all-targets --locked --offline, clippy --all-targets --locked --offline -D warnings, test --workspace --locked --offline: PASS.
- 8 tests passed, 0 failed: five read-only CLI/denial tests plus one blocked-start test per Supervisor, Worker and Verifier. This does not validate production isolation or authorization.
- Artifact: https://github.com/learn-rust-with-me/SEAF/actions/runs/48233255668/artifacts/16250509511 (502-byte ZIP, GitHub-reported SHA-256 c3d4d257fff843f2d18832ad660dcf3ae655caa9f0c8db202b5e2567cc07716f).
- Cargo.lock exact bytes recovered from job log base64 (not a manually constructed dependency resolution and not a claim of ZIP download). Independently decoded and SHA-256 verified in Python: cdb14eed6f6b93a5b7213c7ee8e5cd25e72bf3402dc5aaadfd8458d03ff865a3. Length 531 bytes; Git blob fd307465ca43a4905ee4ad6996817eeb33093023; lock format 4; eight workspace packages 0.1.0, zero third-party dependencies.
- Removed temporary bootstrap-lock workflow after retaining verified evidence; permanent CI still requires committed Cargo.lock and uses --locked.
- Initial PR run https://github.com/learn-rust-with-me/SEAF/actions/runs/48233256702: Specification integrity PASS; Rust and Dependency security jobs intentionally failed Require committed Cargo.lock before tool installation. Not a code failure; do not report overall PASS for that run.
- Runner reported a Node.js action runtime deprecation warning; pin updates should be separately reviewed. This did not fail bootstrap.

## Next gates
1. Check exact new commit and full CI: specification integrity, locked Rust checks, dependency audit/deny and secret scan.
2. Record actual CI run/job outcomes, resolve failures without weakening gates.
3. Obtain outstanding admin approval, actual deployment host/resource checks and pinned Specify CLI initialization/analyze.
4. Do not merge/release or enable runtime execution. T004/T006 remain open until CI evidence is available; T001/T002/T005 pending prerequisites.
