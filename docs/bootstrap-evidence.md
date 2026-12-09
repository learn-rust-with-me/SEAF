# Bootstrap v0.1.0 evidence

Status: **REVIEW_REMEDIATION_ADMIN_GATES_PENDING**. Local environment has no Rust/Cargo/Specify; build and test evidence originates from GitHub Actions.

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

## QA-01 — Verified host-inventory CI (2026-12-09)
- Exact reviewed HEAD: 7606354988d2187af306e579203cff7b9e6d1597; base main: 6e44637e29e1b830aa0b3d4a087be7075281b3b7. HEAD tree from commit creation: 7a726dded05ecf6c8068e96c912dded3da618ab5.
- PR CI run [48250209596](https://github.com/learn-rust-with-me/SEAF/actions/runs/48250209596) completed SUCCESS. Runner checkout logs identify synthetic merge commit f40234fdd76275307b7948dd9167f6a59cca6aa6 and exact HEAD/base pair. GitHub compare HEAD to that merge preview returned ahead=1, behind=0, zero changed files. The merge-preview tree object ID was not separately returned by the connector; file-tree equivalence was checked by comparison. This is not a real merge into main.
- [Rust job 148118443418](https://github.com/learn-rust-with-me/SEAF/actions/runs/48250209596/job/148118443418): fmt, check, clippy, test and unchanged lockfile PASS. Logs: 7 host-inventory unit tests + 6 CLI integration tests + 3 blocked-start tests = 16 passed, 0 failed, 0 ignored.
- [Specification job 148118443334](https://github.com/learn-rust-with-me/SEAF/actions/runs/48250209596/job/148118443334), [Gitleaks job 148118443407](https://github.com/learn-rust-with-me/SEAF/actions/runs/48250209596/job/148118443407), [Dependency job 148118443105](https://github.com/learn-rust-with-me/SEAF/actions/runs/48250209596/job/148118443105): all completed SUCCESS.
- SEC-03 follow-up: security-tool installation log shows yanked pin-project-lite 0.2.16 and serde/serde_core/serde_derive 1.0.229 in tool dependency lockfiles. Application Cargo.lock scan passed, but that does not assess the installed tools' entire dependency closure. Independently review tool provenance, locked dependency graphs and replacement releases; do not suppress warnings or silently upgrade trusted scanners. This finding remains open.
- PR #1 is now open, not draft, not merged. Technical review [6255932618](https://github.com/learn-rust-with-me/SEAF/pull/1#pullrequestreview-6255932618) is COMMENT with technical REQUEST_CHANGES, not independent human approval.
- The above results apply only to source 7606354988d2187af306e579203cff7b9e6d1597, not any subsequent remediation commit. Earlier pending entries describe historical runs. T001/T002/T005 remain open; CI success does not establish Bootstrap acceptance or resource/security enforcement.
- SPEC-01 supplemental tool: tests were authored before implementation; initial import failed because the new module did not exist (not a behavioral red result). Local Python unit test discovery then ran 10 synthetic tests, all passed. Tested source Git blob 871bb1b499dc37986fc5784ce35933d3eecbe747; tested test Git blob e8e701043f6484663a9306568d3a9bb5a79075e8. See docs/spec-kit.md for limits. No official Specify CLI execution, live governance test, new Rust execution or independent acceptance claimed.

## ADR-0001 migration — 2026-12-09
User requested Lightweight Solo Developer Governance for all SEAF. Constitution 2.0.0 proposed; exact amendment and actual enforcement require owner review. Historical evidence remains tied to original revisions. L0/L1 owner-led review if permitted by actual rules; L2 retains independent verification and all runtime gates. No T001/T002/T005 completion, ruleset mutation, approval, merge, release or execution. SEC-01/02 open; SPEC-01 partial; QA-01 awaiting reviewer. Old exact-head merge automation cannot authorize a new revision. New revision needs its own CI.

## T005 read-only governance evidence tool — preparatory scope
Owner-provided ruleset and effective-branch JSON confirmed strict PR/check requirements, thread resolution, no bypass and all four required contexts pinned to GitHub Actions app 15368. Exact prior PR HEAD dc431c56fcbead47eee0285a197de60ade5e82f7 and run 48254869497: all four jobs SUCCESS, 16 Rust tests passed; four review threads unresolved as last verified. New script governance_evidence_review.py compares read-only exported ruleset/branch rules, CI check runs, PR HEAD/base and review threads; the author observed 14 synthetic Python unit tests PASS locally, not GitHub CI. The source/test artifacts in this PR are candidate-controlled and cannot serve as an independent trusted verifier. See docs/t005-evidence-runbook.md. Current new HEAD requires fresh CI. Actual enforcement/privilege separation and T001/T002 remain PENDING; no runtime, merge, release or completion claims.

## SPEC-01 supplemental traceability test-first preparation
Added `scripts/traceability_review.py` and `scripts/tests/test_traceability_review.py` as read-only supplemental design validation. Fifteen synthetic Python unit tests were observed PASS locally in the isolated authoring container (unknown as trusted reviewer evidence). They cover missing/duplicate requirements/tasks, missing story acceptance, wrong user-story mapping, absent CV/fixture, wrong fixture-task links, missing task evidence pointers and incorrect traceability ranges. This addition does not change mandatory GitHub CI, runtime permissions, Constitution, current checked-task flags, Cargo.lock or official Spec Kit pinned templates; new HEAD requires its own GitHub CI. T002, independent semantic validation and SEC-02 trusted verifier remain pending. QA-01 earlier review thread resolved with exact CI proof on e3174ef; its prior CI run does not validate this new commit.

## Canonical field traceability regression — candidate-only
Added five synthetic tests and explicit canonical Entity.field implementing-task citations to the supplemental traceability checker. Twenty Python synthetic tests passed in local container before push. New HEAD requires its own CI; no Rust runtime, mandatory CI workflow, policy, protected verifier or task completion flags changed. This does not close SPEC-01/T002 or SEC-02.

## Verified CI at exact merged-preparation HEAD (historical)
For PR #1 candidate HEAD `8c23b813e55f691d50836c78280eda19d183a7cf` (merge of PR #4 into the feature branch), the GitHub Actions run [48271298801](https://github.com/learn-rust-with-me/SEAF/actions/runs/48271298801) completed **SUCCESS**, all four mandatory jobs: Specification integrity, Rust locked build and tests, Dependency security and Secret scanning. GitHub read-back confirmed base `6e44637e29e1b830aa0b3d4a087be7075281b3b7` and two open SEC-02/SPEC-01 threads. This evidence applies only to that commit; any newer documentation commit requires its own CI. The owner-controlled trusted gate, actual host, official Specify integration and manual L2 approval remain pending. No task marks advanced.
