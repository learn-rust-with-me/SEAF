# Spec Kit integration

Upstream https://github.com/github/spec-kit/tree/v1.4.9; package specify-cli 1.4.9. Five upstream templates and MIT notice are copied as text; exact Git blob identities are recorded in .specify/upstream.toml. Run python3 scripts/check_spec.py for read-only structural and blob checks. This is not the official CLI or its analyze workflow.

After administrator approves tool installation in an isolated development environment (Python 3.11+, uv):
```sh
uv tool install 'specify-cli==1.4.9'
specify --help
specify init seaf-spec-kit-review --integration copilot
```
Use a temporary sibling directory, not the current checkout, to review generated templates/scripts and integration files. Copilot is an example integration, not a requirement or an active connection. Choose the approved agent integration according to the pinned upstream docs. Keep the existing constitution and specs; review diffs before importing any generated files. Do not run community extensions or workflow hooks automatically. Package pin alone does not pin all transitive dependencies; review dependency resolution and provenance before installation.

Follow upstream v1.4.9 SDD: constitution, specify, clarification when needed, plan, tasks, consistency analysis, implement, converge/verify. Agent skills are invoked in the supported agent, not as shell commands. CLI is not installed in the current environment; official analyze and initialization remain pending.

## SPEC-01 supplemental snapshot review
The existing mandatory check_spec.py remains unchanged. The separate proposed scripts/spec_snapshot_review.py can identify byte-level drift in the full spec, constitution, plan, tasks, validation matrix, fixture catalog and other required design documents, missing fixtures, invalid fixture IDs and checked tasks without a recorded external evidence reference.

Run the reviewed checker from an administrator-controlled location, not the candidate checkout, using a stable inert export of the candidate (no concurrent mutation) and an independently retained JSON manifest outside its directory:

```sh
python /path/to/reviewed/spec_snapshot_review.py --candidate /path/to/inert-export --reviewed-manifest /path/to/admin-reviewed-manifest.json
```

Manifest format: a JSON object with a files object mapping every path in REQUIRED to the full lowercase SHA-256 of the administrator-reviewed bytes, and completed_tasks mapping checked task IDs to independently verified evidence references. The administrator must verify contents, provenance, revision binding and actual outcomes before retaining a manifest; do not generate a trusted manifest from an unreviewed candidate or accept an arbitrary reference as proof. Compare reviewed copies, not attacker-writable live files. The tool returns 1 for drift, 2 for invalid input, and 0 only for no detected drift; zero never means approved. It does not authenticate the manifest, verify signatures or URLs, establish semantic equivalence, enforce authorization, or replace Spec Kit analyze.

Local synthetic tests:
```sh
python -m unittest discover -s scripts/tests -v
```
Observed 10 passed. Cases include changed requirement text with unchanged FR ID, missing/duplicate fixture groups, missing external evidence record, invalid manifest, symlink and unchanged snapshot. See bootstrap-evidence.md for exact tested blobs. No change to mandatory CI or acceptance criteria. SPEC-01 remains partially remediated until an independent reviewer validates semantic traceability and completes the pinned official workflow (T002); SEC-02 remains pending actual independent gate enforcement.

## Solo development workflow
Retain the pinned Spec Kit workflow. Use one concise owner acceptance record per PR and L0/L1/L2 risk tiers (ADR-0001). L2 requires separate owner-controlled review and evidence; AI advice is not formal approval. Snapshot hashes are not semantic approval. T002 requires actual approved initialization/analyze, not merely choosing the solo model.

## SPEC-01 targeted traceability review (proposed, not official Spec Kit Analyze)
Run `python3 scripts/traceability_review.py --root .` on a reviewed, immutable copy and `python3 -m unittest discover -s scripts/tests -p test_traceability_review.py -v`. This **supplemental** tool inspects numbered FR-001–020, SC-001–010, 8 independent user-story test sections, T001–058 task IDs, each traceability row, 25 CV test mappings, 14 fixture groups and evidence *references* for checked tasks. It rejects incomplete/incorrect mappings and missing refs, without mutating the repository or granting authority. A text reference is not evidence that a task passed, and a row mapping is not semantic equivalence; changed requirement meaning with unchanged ID still requires independently retained reviewed snapshot and human analysis. Python synthetic tests: 15/15 PASS locally before pushing; CI does not yet run this tool. This does not satisfy T002 until the official pinned Specify workflow and independent semantic analysis are observed and accepted. Candidate-controlled checks do not close SEC-02.

## Exact canonical Entity.field citation regression checks
Supplemental scripts/traceability_review.py now checks each proposed canonical Entity.field in data-model.md against its cited implementation tasks, not just aggregate FR/SC/task ID coverage. Twenty local synthetic tests passed (five additional field mapping cases), source blobs matched the locally executed Python files. No claim of official Spec Kit Analyze or independent trusted acceptance; T002 and SPEC-01 remain open.

## Official CLI attempt on 2026-12-09
On an isolated nonprivileged authoring container, `uv tool install --offline 'specify-cli==1.4.9'` was attempted and failed: Specify CLI 1.4.9 is not in the local package cache and outbound package registry/DNS access is unavailable. No installation, extension hook or official `/speckit.analyze` ran; **T002 remains OPEN**. Use the existing pinned upstream instructions in an approved network-enabled development environment and capture its real results. Candidate-only manual analysis/traceability regression tests are supplemental, not a replacement.
