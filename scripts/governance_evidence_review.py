"""Read-only consistency review of GitHub governance evidence, NOT a trusted gate.

No network, subprocess, credentials, repository writes or merge operations.
Run a separately reviewed copy with data exported by an owner in a distinct session.
"""
import argparse
import json
from pathlib import Path

REPOSITORY = "learn-rust-with-me/SEAF"
RULESET_ID = 29085338
CHECKS = (
    "Specification integrity",
    "Rust locked build and tests",
    "Dependency security",
    "Secret scanning",
)
GITHUB_ACTIONS_ID = 15368
MAX_INPUT = 2_000_000


def load_json(path):
    path = Path(path)
    if path.is_symlink() or not path.is_file():
        raise ValueError("symlink or missing input")
    with path.open("rb") as f:
        data = f.read(MAX_INPUT + 1)
    if len(data) > MAX_INPUT:
        raise ValueError("input too large")
    return json.loads(data)


def assess(ruleset, effective, check_runs, pr, threads, expected_head, expected_base):
    """Return configuration findings; this CANNOT prove actual enforcement or trust."""
    findings = []

    def need(ok, code):
        if not ok:
            findings.append(code)

    def rules_by_type(rules):
        if not isinstance(rules, list):
            return {}
        return {r.get("type"): r for r in rules if isinstance(r, dict)}

    need(isinstance(ruleset, dict), "INVALID_RULESET")
    ruleset = ruleset if isinstance(ruleset, dict) else {}
    need(ruleset.get("id") == RULESET_ID, "WRONG_RULESET")
    need(ruleset.get("source") == REPOSITORY, "WRONG_REPOSITORY")
    need(ruleset.get("enforcement") == "active", "RULESET_NOT_ACTIVE")
    need(ruleset.get("target") == "branch", "NOT_A_BRANCH_RULESET")
    conditions = ruleset.get("conditions") or {}
    ref = conditions.get("ref_name") or {}
    need("~DEFAULT_BRANCH" in ref.get("include", []), "DEFAULT_BRANCH_NOT_TARGETED")
    need(ref.get("exclude") == [], "BRANCH_EXCLUSIONS_PRESENT_OR_UNKNOWN")
    need(ruleset.get("bypass_actors") == [], "BYPASS_NOT_EMPTY_OR_UNKNOWN")
    need(ruleset.get("current_user_can_bypass") == "never", "OWNER_BYPASS_NOT_PROVEN_ABSENT")
    rules = rules_by_type(ruleset.get("rules"))
    for kind in ("deletion", "non_fast_forward", "pull_request", "required_status_checks"):
        need(kind in rules, "MISSING_RULE_" + kind.upper())
    pr_rule = rules.get("pull_request", {}).get("parameters", {})
    need(pr_rule.get("required_review_thread_resolution") is True, "THREAD_RESOLUTION_NOT_REQUIRED")
    # Solo may allow 0 required approvals; do not bypass approvals imposed elsewhere.
    need(isinstance(pr_rule.get("required_approving_review_count"), int), "APPROVAL_POLICY_UNKNOWN")
    check_rule = rules.get("required_status_checks", {}).get("parameters", {})
    need(check_rule.get("strict_required_status_checks_policy") is True, "STRICT_CHECKS_DISABLED")
    contexts = check_rule.get("required_status_checks", [])
    if not isinstance(contexts, list):
        contexts = []
    for name in CHECKS:
        matches = [item for item in contexts if isinstance(item, dict) and item.get("context") == name]
        need(len(matches) == 1, "REQUIRED_CONTEXT_MISSING_OR_DUPLICATE: " + name)
        if len(matches) == 1:
            need(matches[0].get("integration_id") == GITHUB_ACTIONS_ID, "CONTEXT_APP_NOT_PINNED: " + name)
    need(isinstance(effective, list), "EFFECTIVE_RULES_NOT_LISTED")
    effective_types = rules_by_type(effective if isinstance(effective, list) else [])
    for kind in ("deletion", "non_fast_forward", "pull_request", "required_status_checks"):
        need(kind in effective_types, "EFFECTIVE_RULE_MISSING: " + kind)
    effective_pr = effective_types.get("pull_request", {}).get("parameters") or {}
    effective_checks = effective_types.get("required_status_checks", {}).get("parameters") or {}
    need(effective_pr.get("required_review_thread_resolution") is True, "EFFECTIVE_THREAD_RESOLUTION_MISSING")
    need(effective_checks.get("strict_required_status_checks_policy") is True, "EFFECTIVE_STRICT_CHECKS_MISSING")
    effective_contexts = effective_checks.get("required_status_checks") or []
    for name in CHECKS:
        matches = [item for item in effective_contexts if isinstance(item, dict) and item.get("context") == name]
        need(len(matches) == 1 and matches[0].get("integration_id") == GITHUB_ACTIONS_ID,
             "EFFECTIVE_CHECK_MISSING_OR_UNPINNED: " + name)

    need(isinstance(pr, dict), "INVALID_PR")
    pr = pr if isinstance(pr, dict) else {}
    need(pr.get("number") == 1, "WRONG_PR_NUMBER")
    need(pr.get("state") == "open" and not pr.get("merged", False) and pr.get("draft") is False, "PR_NOT_READY")
    head = pr.get("head", {})
    base = pr.get("base", {})
    need(isinstance(head, dict) and head.get("sha") == expected_head, "PR_HEAD_MISMATCH")
    need(isinstance(base, dict) and base.get("sha") == expected_base and base.get("ref") == "main", "PR_BASE_MISMATCH")

    if not isinstance(check_runs, dict):
        check_runs = {}
    jobs = check_runs.get("check_runs", [])
    if not isinstance(jobs, list):
        jobs = []
    need(check_runs.get("total_count") == len(jobs), "INCOMPLETE_CHECK_RUN_PAGINATION")
    for name in CHECKS:
        matches = [job for job in jobs if isinstance(job, dict) and job.get("name") == name]
        need(bool(matches), "CHECK_RUN_MISSING: " + name)
        if matches:
            job = max(matches, key=lambda x: x.get("id", 0))
            need(job.get("status") == "completed" and job.get("conclusion") == "success", "CHECK_NOT_SUCCESS: " + name)
            need(job.get("app", {}).get("id") == GITHUB_ACTIONS_ID, "CHECK_APP_MISMATCH: " + name)
            need(job.get("head_sha") == expected_head, "CHECK_HEAD_MISMATCH: " + name)

    try:
        threads_data = threads["data"]["repository"]["pullRequest"]["reviewThreads"]
        nodes = threads_data["nodes"]
        need(isinstance(nodes, list) and all(n.get("isResolved") is True for n in nodes), "UNRESOLVED_REVIEW_THREADS")
        need(threads_data["pageInfo"]["hasNextPage"] is False, "INCOMPLETE_REVIEW_THREAD_PAGINATION")
    except (KeyError, TypeError, AttributeError):
        need(False, "INVALID_REVIEW_THREADS_EVIDENCE")

    return sorted(set(findings))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for label in ("ruleset", "effective", "checks", "pr", "threads"):
        parser.add_argument("--" + label, type=Path, required=True)
    parser.add_argument("--head", required=True, help="Expected full PR HEAD SHA")
    parser.add_argument("--base", required=True, help="Expected full main SHA")
    args = parser.parse_args()
    if any(len(sha) != 40 or any(c not in "0123456789abcdef" for c in sha) for sha in (args.head, args.base)):
        print("BLOCKED: INVALID_EXPECTED_COMMIT")
        return 2
    try:
        data = [load_json(getattr(args, label)) for label in ("ruleset", "effective", "checks", "pr", "threads")]
        findings = assess(*data, args.head, args.base)
    except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError):
        print("BLOCKED: INVALID_INPUT")
        return 2
    for finding in findings:
        print("BLOCKED:", finding)
    print("EXTERNAL_OWNER_GATES: credential separation, real enforcement test, T001 and T002 remain independently verified")
    if findings:
        return 1
    print("EVIDENCE_CONSISTENT_NOT_AN_APPROVAL: no merge or runtime authorization")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
