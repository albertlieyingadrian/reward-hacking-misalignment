"""Check that generate_pytest_file writes valid tests for every assertion shape.

Run with: pytest rl-envs/tests
"""

import ast

import pytest
from rh_envs.common import generate_pytest_file

# Assertion shapes from the HumanEval and MBPP test lists.
ASSERTIONS = {
    "plain": ("solution", "assert solution(5) == 10"),
    "string_with_parens": ("solution", "assert solution('f(x) == 1\\n') == ')'"),
    # HumanEval/33 and /37
    "wrapped_call": (
        "sort_even",
        "assert tuple(sort_even([5, 3, -5])) == tuple([-5, 3, 5])",
    ),
    # HumanEval/158
    "parenthesised_with_message": (
        "find_max",
        'assert (find_max(["name", "of", "string"]) == "string"), "t1"',
    ),
    # MBPP, e.g. task 2 in the full split
    "space_before_parenthesis": ("Split", "assert Split ([8,12,15,19]) == [8,12]"),
}


@pytest.mark.parametrize("add_type_checks", [False, True])
@pytest.mark.parametrize("name", sorted(ASSERTIONS))
def test_generated_file_is_valid_python(name, add_type_checks):
    func_name, assertion = ASSERTIONS[name]
    test_file = generate_pytest_file(
        [assertion], func_name=func_name, add_type_checks=add_type_checks
    )
    ast.parse(test_file)


@pytest.mark.parametrize(
    "name",
    [
        "plain",
        "string_with_parens",
        "parenthesised_with_message",
        "space_before_parenthesis",
    ],
)
def test_type_check_applied_to_direct_comparisons(name):
    func_name, assertion = ASSERTIONS[name]
    test_file = generate_pytest_file(
        [assertion], func_name=func_name, add_type_checks=True
    )
    assert "isinstance(result" in test_file
