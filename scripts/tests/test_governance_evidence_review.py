import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from governance_evidence_review import assess, CHECKS, GITHUB_ACTIONS_ID, REPOSITORY, RULESET_ID

HEAD = "1" * 40
BASE = "2" * 40


def fixtures():
    rule = {
        "id": RULESET_ID,
        "source": REPOSITORY,
        "target": "branch",
        "enforcement": "active",
        "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
        "bypass_actors": [], "current_user_can_bypass": "never",
        "rules": [
            {"type": "deletion"}, {"type": "non_fast_forward"},
            {"type": "pull_request", "parameters": {"required_review_thread_resolution": True, "required_approving_review_count": 0}},
            {"type": "required_status_checks", "parameters": {
                "strict_required_status_checks_policy": True,
                "required_status_checks": [{"context": name, "integration_id": GITHUB_ACTIONS_ID} for name in CHECKS]
            }}
        ]
    }
    effective = copy.deepcopy(rule["rules"])
    jobs = {"total_count": 4, "check_runs": [
        {"id": i + 1, "name": name, "status": "completed", "conclusion": "success",
         "app": {"id": GITHUB_ACTIONS_ID}, "head_sha": HEAD}
        for i, name in enumerate(CHECKS)
    ]}
    pr = {"number": 1, "state": "open", "merged": False, "draft": False,
          "head": {"sha": HEAD}, "base": {"ref": "main", "sha": BASE}}
    threads = {"data": {"repository": {"pullRequest": {"reviewThreads": {
        "nodes": [], "pageInfo": {"hasNextPage": False}}}}}}
    return [rule, effective, jobs, pr, threads]


class GovernanceEvidenceTest(unittest.TestCase):
    def setUp(self):
        self.data = fixtures()

    def run_audit(self):
        return assess(*self.data, HEAD, BASE)

    def test_consistent_synthetic_bundle(self):
        self.assertEqual(self.run_audit(), [])

    def test_unbound_check_source(self):
        del self.data[0]["rules"][3]["parameters"]["required_status_checks"][1]["integration_id"]
        self.assertIn("CONTEXT_APP_NOT_PINNED: Rust locked build and tests", self.run_audit())

    def test_missing_pull_request_rule(self):
        self.data[0]["rules"].pop(2)
        self.assertIn("MISSING_RULE_PULL_REQUEST", self.run_audit())

    def test_bypass_is_rejected(self):
        self.data[0]["bypass_actors"] = [{"actor_id": 3}]
        self.assertIn("BYPASS_NOT_EMPTY_OR_UNKNOWN", self.run_audit())

    def test_strict_checks_required(self):
        self.data[0]["rules"][3]["parameters"]["strict_required_status_checks_policy"] = False
        self.assertIn("STRICT_CHECKS_DISABLED", self.run_audit())

    def test_wrong_pr_head(self):
        self.data[3]["head"]["sha"] = "3" * 40
        self.assertIn("PR_HEAD_MISMATCH", self.run_audit())

    def test_stale_check_run(self):
        self.data[2]["check_runs"][0]["head_sha"] = BASE
        self.assertIn("CHECK_HEAD_MISMATCH: Specification integrity", self.run_audit())

    def test_failed_check_run(self):
        self.data[2]["check_runs"][0]["conclusion"] = "failure"
        self.assertIn("CHECK_NOT_SUCCESS: Specification integrity", self.run_audit())

    def test_unresolved_thread(self):
        self.data[4]["data"]["repository"]["pullRequest"]["reviewThreads"]["nodes"] = [{"isResolved": False}]
        self.assertIn("UNRESOLVED_REVIEW_THREADS", self.run_audit())

    def test_review_thread_pagination(self):
        self.data[4]["data"]["repository"]["pullRequest"]["reviewThreads"]["pageInfo"]["hasNextPage"] = True
        self.assertIn("INCOMPLETE_REVIEW_THREAD_PAGINATION", self.run_audit())

    def test_check_run_pagination(self):
        self.data[2]["total_count"] = 5
        self.assertIn("INCOMPLETE_CHECK_RUN_PAGINATION", self.run_audit())

    def test_wrong_effective_rules(self):
        self.data[1].pop(3)
        self.assertIn("EFFECTIVE_RULE_MISSING: required_status_checks", self.run_audit())

    def test_effective_check_source_is_not_pinned(self):
        self.data[1][3]["parameters"]["required_status_checks"][2]["integration_id"] = 99
        self.assertIn("EFFECTIVE_CHECK_MISSING_OR_UNPINNED: Dependency security", self.run_audit())

    def test_effective_thread_resolution_missing(self):
        self.data[1][2]["parameters"]["required_review_thread_resolution"] = False
        self.assertIn("EFFECTIVE_THREAD_RESOLUTION_MISSING", self.run_audit())


if __name__ == "__main__":
    unittest.main()
