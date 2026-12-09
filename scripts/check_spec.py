"""Read-only bootstrap checks; not a replacement for Spec Kit analyze."""
from pathlib import Path
import hashlib
import re
import tomllib

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "specs/001-governed-evolution-platform"


def require(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def read(path):
    return path.read_text(encoding="utf-8")


for name in (
    "spec.md", "plan.md", "research.md", "data-model.md",
    "contracts/control-plane.md", "threat-model.md", "quickstart.md",
    "tasks.md", "checklists/requirements.md",
):
    require((SPEC / name).is_file(), f"missing {name}")

spec = read(SPEC / "spec.md")
tasks = read(SPEC / "tasks.md")
for prefix, count in (("FR", 20), ("SC", 10)):
    ids = re.findall(r"\*\*(" + prefix + r"-\d{3})\*\*", spec)
    require(ids == [f"{prefix}-{i:03d}" for i in range(1, count + 1)],
            f"{prefix} identifiers")
stories = re.findall(r"^### User Story (\d+) ", spec, re.M)
require(stories == [str(i) for i in range(1, 9)], "user story IDs")
ids = re.findall(r"^- \[[ xX]\] (T\d{3}) ", tasks, re.M)
require(ids == [f"T{i:03d}" for i in range(1, 59)], "task IDs")
for story in stories:
    require(f"[US{story}]" in tasks, f"missing tasks for US{story}")

pin = tomllib.loads(read(ROOT / ".specify/upstream.toml"))


def git_blob_digest(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


for name, digest in pin["template_blobs"].items():
    require(git_blob_digest(ROOT / ".specify/templates" / name) == digest,
            f"upstream blob mismatch: {name}")
require(
    git_blob_digest(ROOT / ".specify/third-party/spec-kit-LICENSE")
    == pin["license_blob_sha"],
    "upstream license blob mismatch",
)
print("PASS: document inventory, IDs, story coverage and pinned template blobs")
