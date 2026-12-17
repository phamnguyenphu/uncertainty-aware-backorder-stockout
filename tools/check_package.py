"""Validate the distributed source notebook and evidence without running the experiment."""

from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "shortage_risk.ipynb"
EVIDENCE = ROOT / "evidence"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    require(notebook["nbformat"] == 4, "Expected notebook format 4.")
    manifest = json.loads((EVIDENCE / "manifest.json").read_text(encoding="utf-8"))
    sources = []
    questions = []
    ids = set()
    for cell in notebook["cells"]:
        cell_id = cell["id"]
        require(cell_id not in ids, f"Duplicate cell ID: {cell_id}")
        ids.add(cell_id)
        require(not cell.get("metadata") and not cell.get("attachments"),
                f"Unexpected execution metadata or attachments in {cell_id}.")
        source = "".join(cell["source"])
        if cell["cell_type"] == "code":
            require(cell.get("execution_count") is None and not cell.get("outputs"),
                    f"Unexpected saved execution in {cell_id}.")
            compile(source, f"{NOTEBOOK.name}:{cell_id}", "exec")
            sources.append(cell["source"])
        elif cell["cell_type"] == "markdown":
            questions.extend(re.findall(r"^## RQ([1-7]) ", source, re.MULTILINE))
    require(questions == list("1234567"), "Missing or out-of-order research questions.")
    encoded = json.dumps(sources, ensure_ascii=False, separators=(",", ":")).encode()
    require(sha256(encoded).hexdigest() == manifest["code_source_sha256"],
            "Executable cell source differs from the verified release.")

    declared = set()
    for entry in manifest["evidence"]:
        path = (ROOT / entry["file"]).resolve()
        require(path.is_relative_to(EVIDENCE) and path not in declared,
                f"Unexpected or duplicate evidence path: {entry['file']}")
        require(path.is_file() and sha256(path.read_bytes()).hexdigest() == entry["sha256"],
                f"Evidence is absent or has changed: {entry['file']}")
        declared.add(path)
    actual = {p.resolve() for p in EVIDENCE.rglob("*") if p.is_file()}
    require(actual == declared | {EVIDENCE / "manifest.json", EVIDENCE / "README.md"},
            "Unregistered file in the evidence directory.")
    print(f"Validated {len(sources)} executable cells, seven questions, and {len(declared)} evidence files.")


if __name__ == "__main__":
    main()
