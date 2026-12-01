"""Check the ten assigned pages, their referenced files, and optional CLI help.

This checks repository structure and command startup. It does not perform API
retrieval, render the site, evaluate interpretation, or certify accessibility.
"""
import argparse
import ast
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check_delivery(check_cli=False):
    inventory = json.loads((ROOT / "review/page_inventory.json").read_text(encoding="utf-8"))
    pages = inventory["assigned_pages"]
    if len(pages) != 10 or len({p["page"] for p in pages}) != 10:
        raise ValueError("Expected ten unique assigned pages")
    runner = ROOT / "ACS_Examples_Builder/build_acs_examples.py"
    module = ast.parse(runner.read_text(encoding="utf-8"))
    jobs = next(ast.literal_eval(n.value) for n in module.body
                if isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == "JOBS" for t in n.targets))
    job_map = {j[0]: j for j in jobs}
    permalinks = set()
    for source in ROOT.rglob("*.md"):
        if any(part.startswith(".") or part == "_site" for part in source.relative_to(ROOT).parts):
            continue
        if "baseline_originals" in source.parts or "proposed_before_combination" in source.parts:
            continue
        match = re.search(r"^permalink:\s*([^\n]+)", source.read_text(encoding="utf-8"), re.M)
        if match:
            permalinks.add("/" + match.group(1).strip().strip("'\"").lstrip("/"))
    results = []
    for page in pages:
        path = ROOT / page["page"]
        text = path.read_text(encoding="utf-8")
        job = job_map[page["acs_job"]]
        if (ROOT / "ACS_Examples_Builder/examples/python" / job[2]) != ROOT / page["python_source"]:
            raise ValueError("Runner mapping differs from page inventory: " + page["page"])
        if text.count("--only " + page["acs_job"] + " ") != 1:
            raise ValueError("Expected one page-specific runner command: " + page["page"])
        if not (ROOT / page["python_source"]).is_file():
            raise ValueError("Missing Python source: " + page["python_source"])
        for target in re.findall(r"\{\{\s*'([^']+)'\s*\|\s*relative_url\s*\}\}", text):
            if not (ROOT / target.lstrip("/")).is_file() and target not in permalinks:
                raise ValueError("Unresolved page reference: " + page["page"] + " -> " + target)
        for alt in re.findall(r"!\[([^\]]*)\]", text):
            if not alt.strip():
                raise ValueError("Empty figure description: " + page["page"])
        for target in page["acs_images"] + page["acs_csvs"] + [page["acs_data_table"]]:
            if not (ROOT / target).is_file():
                raise ValueError("Missing inventoried asset: " + target)
        if check_cli:
            completed = subprocess.run(
                [sys.executable, str(ROOT / page["python_source"]), "--help"],
                cwd=ROOT, capture_output=True, text=True, timeout=60)
            if completed.returncode:
                raise RuntimeError("CLI help failed for " + page["python_source"] + "\n" + completed.stderr)
        results.append({"page": page["page"], "job": page["acs_job"],
                        "references": "passed", "cli_help": "passed" if check_cli else "not run"})
    dry = subprocess.run([sys.executable, str(runner), "--dry-run"], cwd=ROOT,
                         capture_output=True, text=True, timeout=30)
    if dry.returncode:
        raise RuntimeError("Runner dry-run failed: " + dry.stderr)
    return {"assigned_pages": len(results), "results": results, "runner_dry_run": "passed",
            "limits": ["No live API call or full chart regeneration",
                       "Image descriptions checked for presence only",
                       "No rendered-site, screen-reader, R-parity, or participant evaluation"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-cli", action="store_true")
    args = parser.parse_args()
    print(json.dumps(check_delivery(args.check_cli), indent=2))
