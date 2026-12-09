"""Supplemental snapshot drift check; NOT an approval gate or Spec Kit analyze.

Run only a separately reviewed copy against an inert, stable candidate export.
The administrator must keep the manifest and checker outside candidate control.
A matching hash or evidence reference does not establish correctness or approval.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

PREFIX = "specs/001-governed-evolution-platform/"
REQUIRED = tuple(PREFIX + name for name in (
    "spec.md", "tasks.md", "contracts/validation-matrix.md",
    "contracts/fixtures-v1.json", "plan.md", "data-model.md",
    "contracts/control-plane.md", "threat-model.md", "research.md",
    "quickstart.md", "checklists/requirements.md",
)) + (".specify/memory/constitution.md",)
MAX_BYTES = 2 * 1024 * 1024


def read_limited(path):
    if not path.is_file():
        raise ValueError("not a regular file")
    with path.open("rb") as handle:
        data = handle.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("file too large")
    return data


def snapshot_file(root, name):
    path = root
    for part in Path(name).parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("symlink not allowed")
    return read_limited(path)


def inspect(root, manifest):
    if not isinstance(manifest, dict):
        return ["INVALID_MANIFEST"]
    hashes = manifest.get("files")
    evidence = manifest.get("completed_tasks")
    if not isinstance(hashes, dict) or not isinstance(evidence, dict):
        return ["INVALID_MANIFEST"]
    issues = []
    files = {}
    for name in REQUIRED:
        expected = hashes.get(name)
        if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected):
            issues.append(f"MISSING_TRUSTED_DIGEST {name}")
        try:
            data = snapshot_file(root, name)
            files[name] = data.decode("utf-8")
        except (OSError, ValueError):
            issues.append(f"MISSING_OR_UNREADABLE {name}")
            continue
        if hashlib.sha256(data).hexdigest() != expected:
            issues.append(f"DIGEST_MISMATCH {name}")
    if REQUIRED[1] in files:
        checked = re.findall(r"^- \[[xX]\] (T\d{3}) ", files[REQUIRED[1]], re.M)
        for task in sorted(set(checked)):
            ref = evidence.get(task)
            if not isinstance(ref, str) or not ref.strip():
                issues.append(f"MISSING_TASK_EVIDENCE {task}")
    if REQUIRED[3] in files:
        try:
            cases = json.loads(files[REQUIRED[3]])["cases"]
            expected_ids = [f"CV-{i:02}" for i in range(1, 15)]
            if not isinstance(cases, list) or [c["id"] for c in cases] != expected_ids:
                raise ValueError("unexpected fixture IDs")
            if any(not isinstance(c["vectors"], list) or not c["vectors"] or
                   any(not isinstance(v, dict) for v in c["vectors"]) for c in cases):
                raise ValueError("missing vectors")
        except (ValueError, KeyError, TypeError):
            issues.append("INVALID_FIXTURE_GROUPS")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--reviewed-manifest", type=Path, required=True)
    args = parser.parse_args()
    try:
        root = args.candidate.resolve(strict=True)
        manifest_path = args.reviewed_manifest.resolve(strict=True)
        if not root.is_dir() or manifest_path.is_relative_to(root):
            raise ValueError("manifest must be outside candidate tree")
        manifest = json.loads(read_limited(manifest_path).decode("utf-8"))
        issues = inspect(root, manifest)
    except (OSError, ValueError):
        print("BLOCKED: INVALID_INPUT_OR_MANIFEST")
        return 2
    for issue in issues:
        print(issue)
    if issues:
        print("BLOCKED: SNAPSHOT_REVIEW_REQUIRED")
        return 1
    print("NO_SNAPSHOT_DRIFT_DETECTED: independent review still required")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
