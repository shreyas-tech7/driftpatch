"""evals/cases.jsonl is valid and every case names a test that exists."""

import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEYS = {"id", "input", "expected", "covered_by"}


def _cases():
    lines = (ROOT / "evals/cases.jsonl").read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def _test_names(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {node.name for node in tree.body if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")}


def test_cases_have_the_fields_and_unique_ids():
    cases = _cases()
    assert 5 <= len(cases) <= 10
    assert all(set(c) == KEYS for c in cases)
    assert len({c["id"] for c in cases}) == len(cases)


def test_every_case_names_a_real_test():
    missing = []
    for c in _cases():
        rel, _, name = c["covered_by"].partition("::")
        path = ROOT / rel
        if not path.is_file() or name not in _test_names(path):
            missing.append(c["covered_by"])
    assert missing == []
