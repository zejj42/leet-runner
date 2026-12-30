"""The list of problems, and the ways to name one."""

import pytest

from leetkit.catalog import all_problems, find

from helpers import problem


def test_the_whole_list_is_here_and_every_folder_name_is_unique():
    problems = all_problems()
    assert [p.number for p in problems if not p.off_list] == list(range(1, 170))
    assert [p.number for p in problems if p.off_list and p.folder.exists()] == list(range(170, 179))
    assert len({p.folder.name for p in problems}) == len(problems)
    assert len({p.slug for p in problems}) == len(problems)


@pytest.mark.parametrize("reference", ["1", "001", "two-sum", "two sum", "Two Sum", "TWO-SUM", "001_two_sum"])
def test_a_problem_can_be_named_many_ways(reference):
    assert find(reference).slug == "two-sum"


@pytest.mark.parametrize("reference", ["172", "lc904", "172_fruit_into_baskets", "lc0904_fruit_into_baskets"])
def test_off_list_problems_go_by_their_number_and_their_leetcode_id(reference):
    assert find(reference).slug == "fruit-into-baskets"


def test_an_ambiguous_or_unknown_name_says_so():
    with pytest.raises(LookupError, match="several"):
        find("tree")
    with pytest.raises(LookupError, match="No problem"):
        find("no such problem anywhere")
