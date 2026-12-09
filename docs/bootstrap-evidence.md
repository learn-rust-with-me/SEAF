# Bootstrap v0.1.0 evidence

Status: **BOOTSTRAP_CI_PASSED_ADMIN_GATES_PENDING**. Local environment has no Rust/Cargo/Specify; build and test evidence originates from GitHub Actions.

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

## Remaining acceptance gates
1. T001: administrator approval of constitution/scope and actual deployment host/resource profile. See [host readiness](host-readiness.md).
2. T002: reviewed Specify CLI initialization and official workflow/analyze; pinned template checks are not the CLI.
3. T005: independently verify GitHub main ruleset, required check contexts and reviewer separation.
4. T004 and T006 are complete for the observed bootstrap baseline below. Later commits require their own CI. No merge, release, autonomous execution or Foundation implementation until remaining applicable gates are accepted.

## CI incident — 2026-12-09
- Exact source: e73bfc2f8983726d33da8b1b25adfa684041a1e0.
- Run: https://github.com/learn-rust-with-me/SEAF/actions/runs/48233441714 — completed, FAILURE (3/4 jobs successful).
- Specification integrity (148062647699), Rust locked build and tests (148062648085), Secret scanning (148062648103): PASS. Eight Rust tests passed; Cargo.lock unchanged; Gitleaks reported no leaks in Git history and directory scan.
- Dependency security job 148062648048: tools installed successfully; cargo audit completed before cargo deny failed to parse RUSTSEC-2026-0124 due to unsupported CVSS version 4.0. This is a scanner compatibility failure, not proof of a vulnerability in SEAF or proof that dependencies are free of vulnerabilities.
- Maintainer-authorized remediation on the same draft PR: pin cargo-deny 0.22.3 (release 2026-12-03, upstream https://github.com/EmbarkStudios/cargo-deny/tree/0.22.3, release commit ad2e4bfa0993badcdc05f40041a967f181494886). Upstream Cargo.toml requires Rust 1.95.0, compatible with pinned 1.99.0. Upstream advisory parser https://github.com/EmbarkStudios/cargo-deny/blob/0.22.3/src/advisories/helpers/parse.rs stores CVSS metadata as a string, rather than parsing the score version with the old rustsec dependency. Upstream changelog records its replacement of rustsec parsing in 0.19.1.
- Keep cargo audit --deny warnings and cargo deny --locked check; add separate named steps, version output and lockfile immutability check. Set unmaintained and unsound scope to all and ignore to empty; preserve yanked deny, license allowlist, bans and source restrictions. Do not suppress the advisory or use a stale database. No change to application code, Cargo.lock, constitution, runtime permissions or protected branch.
- At the time of this incident report, the new security-tool pin was awaiting verification. See the subsequent successful run below. T001/T002/T005 and all runtime gates remain open. Independent review required before merge or release.

## Verified full CI baseline — 2026-12-09
- Source head: efe72ea096dedf1587a58a152cd24f2ebe72738c.
- Run: https://github.com/learn-rust-with-me/SEAF/actions/runs/48244643313 — completed SUCCESS.
- [Specification integrity](https://github.com/learn-rust-with-me/SEAF/actions/runs/48244643313/job/148099978921): PASS.
- [Rust locked build and tests](https://github.com/learn-rust-with-me/SEAF/actions/runs/48244643313/job/148099979320): PASS; fmt, check, clippy, test and lockfile unchanged. Job logs confirm 8 passed, 0 failed.
- [Dependency security](https://github.com/learn-rust-with-me/SEAF/actions/runs/48244643313/job/148099979393): PASS. Log reports Cargo Audit 0.22.1, Cargo Deny 0.22.3, 1629 advisories loaded from live RustSec DB, eight workspace packages scanned, and "advisories ok, bans ok, licenses ok, sources ok". Lockfile unchanged. No ignore added.
- [Secret scanning](https://github.com/learn-rust-with-me/SEAF/actions/runs/48244643313/job/148099979573): PASS.
- Non-blocking diagnostics: unused MIT allowlist entry (no matching Cargo dependency) and checkout action Node.js 20 deprecation notice. Retain intentional allowlist; review action upgrade separately. These diagnostics do not prove absence of all security risk.
- Read-back PR head/base confirmed: PR #1 draft/open; base main unchanged at 6e44637e29e1b830aa0b3d4a087be7075281b3b7.
- T003, T004, T006 complete for this baseline. T001, T002 and T005 remain pending. The follow-up commit records evidence and prepares specifications only; its own CI is required. No application runtime tests, independent reviewer approval or real host enforcement were performed.

## Follow-up baseline and preparatory code
- Source 423f88222d815d3714ff2a9f1d7ce434f093df44, run https://github.com/learn-rust-with-me/SEAF/actions/runs/48245584010: all four jobs completed successfully.
- T001 preparation: read-only Rust host-inventory command and parser/CLI tests authored; no execution or authorization. The output remains UNVERIFIED, does not replace real-host evidence or admin approval. T001 remains open.
- T007/T008 preparation: 14 draft fixture groups, 38 example vectors, for later test-first implementation; no contract runtime or T007/T008 PASS claim. T001/T002/T005 prerequisites remain unchanged.
- New-head CI required. Current container lacks rustc/cargo/rustfmt; new Rust tests have not been run locally. No change to constitution, CI, permissions, lockfile, trusted core or runtime placeholders. No merge or release.

## Host inventory CI formatting remediation
- Run https://github.com/learn-rust-with-me/SEAF/actions/runs/48246969467, source a35d7683a5aac3e92ea89ea309bc6c5a453a07a3: completed with 3/4 jobs successful. Specification integrity, Dependency security and Secret scanning passed. Rust job 148107735295 failed at cargo fmt --all -- --check; check/clippy/test were skipped.
- Applied exactly the four line-wrapping changes reported by Rustfmt in host_inventory.rs and cli.rs. Verified whitespace-only Rust changes; no behavior, test assertions, dependency, CI configuration or policy changes. New-head CI required; no claim of 16 passing tests until observed.
- Owner requested merge after passing CI and continued development. Independent review, ruleset/administrative prerequisites, actual host verification and pinned Spec Kit CLI status remain separate acceptance conditions. No automatic bypass, deployment, release or execution enablement.
