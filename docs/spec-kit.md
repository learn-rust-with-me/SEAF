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
