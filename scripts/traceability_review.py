"""Supplemental, read-only Spec Kit traceability audit, never an approval.

This audit checks machine-checkable links and evidence *references* only. It does
not prove semantic correctness, test execution, owner approval or provenance.
"""
import argparse
import json
from pathlib import Path
import re

SPEC_REL = "specs/001-governed-evolution-platform"
MAX_BYTES = 2_000_000


def _take_ids(cell, kind):
    """Expand shorthand like FR-001-004,019-020 and T011-020,T056."""
    out = []
    prefix = (kind + "-") if kind != "T" else "T"
    for token in cell.replace("–", "-").split(","):
        token = token.strip()
        if not token:
            raise ValueError("empty ID range")
        token = token.removeprefix(prefix)
        match = re.fullmatch(r"(\d{3})(?:-(?:(?:FR-|SC-|T))?(\d{3}))?", token)
        if not match:
            raise ValueError("invalid " + kind + " reference: " + token)
        lo, hi = int(match.group(1)), int(match.group(2) or match.group(1))
        if hi < lo or hi - lo > 200:
            raise ValueError("bad ID range")
        out.extend(prefix + f"{index:03d}" for index in range(lo, hi + 1))
    return out


def inspect(spec, tasks, matrix, fixtures, evidence, data_model=None):
    issues = []

    def fail(cond, reason):
        if not cond:
            issues.append(reason)

    requirements = {}
    for kind, width in (("FR", 20), ("SC", 10)):
        entries = re.findall(r"^- \*\*(" + kind + r"-\d{3})\*\*: (.+)$", spec, re.M)
        identifiers = [key for key, _ in entries]
        expected = [f"{kind}-{i:03d}" for i in range(1, width + 1)]
        fail(identifiers == expected, "SPEC_IDENTIFIERS_" + kind)
        requirements[kind] = set(identifiers)
        fail(all(len(description.strip()) >= 16 for _, description in entries), "EMPTY_REQUIREMENT_" + kind)

    story_blocks = re.findall(r"^### User Story (\d+)\b([^\n]*)\n(.*?)(?=^### User Story |^### Edge Cases|\Z)", spec, re.M | re.S)
    fail([n for n, _, _ in story_blocks] == list(map(str, range(1, 9))), "STORY_SET")
    for n, title, body in story_blocks:
        fail(bool(title.strip()) and "**Independent Test**" in body and "**Acceptance Scenarios**" in body,
             "STORY_ACCEPTANCE_MISSING: US" + n)

    task_rows = re.findall(r"^- \[([ xX])\] (T\d{3})\b([^\n]*)$", tasks, re.M)
    ids = [task_id for _, task_id, _ in task_rows]
    expected_tasks = [f"T{i:03d}" for i in range(1, 59)]
    fail(ids == expected_tasks, "TASK_IDENTIFIERS")
    task_set = set(ids)
    tagged = {}
    for _, task_id, tail in task_rows:
        for story in re.findall(r"\[US(\d+)\]", tail):
            tagged.setdefault("US" + story, set()).add(task_id)

    coverage = {"FR": set(), "SC": set(), "T": set()}
    trace = tasks.partition("## Traceability")[2].partition("## Implementation Strategy")[0]
    rows = re.findall(r"^\|\s*(US[1-8]|Shared)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|", trace, re.M)
    fail(len(rows) == 9 and {row[0] for row in rows} == {f"US{i}" for i in range(1, 9)} | {"Shared"},
         "TRACEABILITY_ROWS")
    seen_rows = set()
    for story, req_col, sc_col, tasks_col in rows:
        fail(story not in seen_rows, "TRACEABILITY_DUPLICATE_ROW: " + story)
        seen_rows.add(story)
        for kind, cell in (("FR", req_col), ("SC", sc_col), ("T", tasks_col)):
            try:
                refs = _take_ids(cell, kind)
            except ValueError:
                issues.append("INVALID_TRACEABILITY_REFERENCE: " + story + " " + kind)
                continue
            actual = requirements.get(kind, task_set)
            fail(set(refs) <= actual, "UNKNOWN_TRACEABILITY_REFERENCE: " + story + " " + kind)
            coverage[kind].update(refs)
            if kind == "T" and story != "Shared":
                fail(tagged.get(story, set()) <= set(refs), "STORY_TASK_MISMATCH: " + story)
    for kind in ("FR", "SC", "T"):
        fail(coverage[kind] == requirements.get(kind, task_set), "TRACEABILITY_COVERAGE_" + kind)

    matrix_rows = re.findall(r"^\|\s*(CV-\d{2})\s*\|([^|]*)\|([^|]*)\|([^|]*)\|", matrix, re.M)
    fail([row[0] for row in matrix_rows] == [f"CV-{i:02d}" for i in range(1, 26)], "VALIDATION_MATRIX_IDS")
    matrix_ids = {}
    for cv_id, description, outcome, test_tasks in matrix_rows:
        t_refs = set(re.findall(r"T\d{3}", test_tasks))
        matrix_ids[cv_id] = t_refs
        fail(bool(description.strip() and outcome.strip()) and t_refs and t_refs <= task_set,
             "VALIDATION_MATRIX_MAPPING: " + cv_id)

    try:
        cases = fixtures["cases"]
        if not isinstance(cases, list):
            raise TypeError("cases not a list")
        fail([c["id"] for c in cases] == [f"CV-{i:02d}" for i in range(1, 15)], "FIXTURE_ID_COVERAGE")
        for case in cases:
            case_id = case["id"]
            refs = case["task_refs"]
            fail(bool(refs) and set(refs) <= matrix_ids.get(case_id, set()), "FIXTURE_TASK_MAPPING: " + case_id)
            vectors = case["vectors"]
            fail(isinstance(vectors, list) and bool(vectors) and
                 all(isinstance(v, dict) and "input" in v and "expect" in v for v in vectors),
                 "FIXTURE_VECTORS: " + case_id)
    except (ValueError, KeyError, TypeError, AttributeError):
        issues.append("INVALID_FIXTURE_CATALOG")

    # Optional constrained-field citation audit: exact Entity.field references only.
    # A field merely appearing somewhere in tasks is not an implementing citation;
    # it must appear in a task declared for that field in data-model.md.
    if data_model is not None:
        field_rows = re.findall(r"^\|\s*([A-Z][A-Za-z0-9]+\.[a-z][a-z0-9_]*)\s*\|([^|]*)\|([^|]*)\|", data_model, re.M)
        fail(bool(field_rows), "CANONICAL_FIELD_TABLE_MISSING")
        task_text = {task_id: tail for _, task_id, tail in task_rows}
        seen_fields = set()
        for field, constraint, task_refs in field_rows:
            fail(field not in seen_fields, "DUPLICATE_CANONICAL_FIELD: " + field)
            seen_fields.add(field)
            refs = set(re.findall(r"T\d{3}", task_refs))
            fail(bool(refs) and refs <= task_set, "INVALID_CANONICAL_FIELD_TASKS: " + field)
            fail(len(constraint.strip()) >= 12, "CANONICAL_FIELD_CONSTRAINT_UNSPECIFIED: " + field)
            fail(any(field in task_text.get(task_id, "") for task_id in refs),
                 "CANONICAL_FIELD_NOT_CITED_BY_IMPLEMENTING_TASK: " + field)

    completed = [task_id for checked, task_id, _ in task_rows if checked.lower() == "x"]
    for task_id in completed:
        fail(bool(re.search(r"(?<![A-Z\d])" + re.escape(task_id) + r"(?!\d)", evidence)),
             "MISSING_EVIDENCE_POINTER: " + task_id)
    fail("https://github.com/learn-rust-with-me/SEAF/actions/runs/" in evidence if completed else True,
         "MISSING_CI_EVIDENCE_LINK")
    return sorted(set(issues))


def _read(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("unsafe or missing input")
    with path.open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("input too large")
    return data.decode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    try:
        root = args.root.resolve(strict=True)
        spec = root / SPEC_REL
        problems = inspect(_read(spec / "spec.md"), _read(spec / "tasks.md"),
                           _read(spec / "contracts/validation-matrix.md"),
                           json.loads(_read(spec / "contracts/fixtures-v1.json")),
                           _read(root / "docs/bootstrap-evidence.md"),
                           _read(spec / "data-model.md"))
    except (OSError, UnicodeError, TypeError, ValueError, KeyError):
        print("BLOCKED: INVALID_INPUT_OR_DOCUMENT")
        return 2
    for issue in problems:
        print("BLOCKED:", issue)
    print("MANDATORY_EXTERNAL_REVIEW: semantic analysis, task evidence and Spec Kit CLI not verified by this tool")
    if problems:
        return 1
    print("STRUCTURAL_TRACEABILITY_CONSISTENT_NOT_AN_APPROVAL")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
