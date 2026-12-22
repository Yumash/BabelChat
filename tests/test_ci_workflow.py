"""Keep the general CI test-count guard covered."""

from __future__ import annotations

import pathlib

import pytest

yaml = pytest.importorskip("yaml", reason="PyYAML parses the workflow")

WORKFLOW = pathlib.Path(__file__).resolve().parent.parent / ".github" / "workflows" / "ci.yml"


@pytest.fixture(scope="module")
def steps() -> list[dict]:
    document = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
    return document["jobs"]["lint-and-test"]["steps"]


def named(steps: list[dict], fragment: str) -> int:
    """Index of the first step whose name contains `fragment`, or -1."""
    for index, step in enumerate(steps):
        if fragment.lower() in (step.get("name") or "").lower():
            return index
    return -1


def declared_test_functions() -> int:
    """Test functions defined in this suite — a genuine lower bound, since
    parametrisation only ever multiplies them."""
    import ast

    total = 0
    for path in pathlib.Path(__file__).resolve().parent.glob("test_*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        total += sum(
            1
            for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef) and node.name.startswith("test_")
        )
    return total


def test_the_test_count_guard_is_not_set_below_the_suite(steps):
    """The ratchet had been set from a developer machine's figure while CI
    collected fifty fewer tests, so it could not pass however green the suite
    was — a number that can never be met is not a gate, it is noise. The other
    direction is the one arithmetic can check: a ratchet quietly lowered to get
    a red build green stops guarding anything at all."""
    guard = steps[named(steps, "guard test count")]
    declared = int(guard["env"]["MIN_TESTS"])
    functions = declared_test_functions()

    assert functions > 100, f"the scan found only {functions} test functions — it has stopped working"
    assert declared >= functions, (
        f"MIN_TESTS={declared} is below the {functions} test functions this suite defines, "
        f"so tests could be deleted without the ratchet noticing"
    )
