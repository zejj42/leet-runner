"""The list of problems, and the ways to name one."""

import pytest

from leetkit.catalog import all_problems, find, judged


def test_the_whole_list_is_here_and_every_folder_name_is_unique():
    problems = all_problems()
    assert [p.number for p in problems if not p.off_list] == list(range(1, 170))
    assert [p.number for p in problems if p.off_list] == list(range(170, 179))
    assert all(p.folder.exists() for p in problems)
    assert len({p.folder.name for p in problems}) == len(problems)
    assert find("two-sum").url == "https://leetcode.com/problems/two-sum/"
    assert len({p.slug for p in problems}) == len(problems)


def test_the_list_says_what_the_statements_say():
    differ = []
    for problem in all_problems():
        head = (problem.folder / "README.md").read_text(encoding="utf-8").split("\n", 4)
        where = " · ".join(part for part in (problem.topic, problem.list, problem.section) if part)
        assert head[0] == f"# {problem.leetcode_id}. {problem.title}"
        assert f'<span class="where">{where}</span>' in head[2], problem.slug
        if f">{problem.difficulty.capitalize()}</span>" not in head[2]:
            differ.append(problem.slug)
    assert differ == ["add-binary"]                         # LeetCode's page says medium, every list of its problems easy


ENTRY = {"leetcode_id": 1, "title": "Two Sum", "slug": "two-sum", "difficulty": "easy", "topics": ["hash-table"]}
JUDGE = {"number": 1, "topic": "array", "list": "First 75", "section": ""}


def without(fields, key):
    return {name: value for name, value in fields.items() if name != key}


@pytest.mark.parametrize("entry, judge, complaint", [
    (ENTRY, True, "the judge of 'two-sum' is True, not an object"),
    (ENTRY, None, "the judge of 'two-sum' is None, not an object"),
    *[(ENTRY, without(JUDGE, key), f"the judge of 'two-sum' has no {key}") for key in JUDGE],
    *[(ENTRY, {**JUDGE, key: None}, f"the {key} of the judge of 'two-sum' is None, not") for key in JUDGE],
    (ENTRY, {**JUDGE, "number": "1"}, "the number of the judge of 'two-sum' is '1', not a number"),
    (ENTRY, {**JUDGE, "extra_id": 1}, "'two-sum' has both a leetcode_id and an extra_id"),
    (without(ENTRY, "leetcode_id"), JUDGE, "'two-sum' has no leetcode_id"),
    (without(ENTRY, "leetcode_id"), {**without(JUDGE, "number"), "extra_id": "x001"}, "the extra_id of the judge of 'two-sum' is 'x001'"),
    (without(ENTRY, "title"), JUDGE, "'two-sum' has no title"),
    ({**ENTRY, "difficulty": None}, JUDGE, "the difficulty of 'two-sum' is None, not text"),
    (without(ENTRY, "slug"), JUDGE, "'Two Sum'.* has no slug"),
])
def test_what_is_written_wrong_is_named(entry, judge, complaint):
    with pytest.raises(ValueError, match=f"problems.json: .*{complaint}"):
        judged([{**entry, "judge": judge}])


def test_the_problems_come_in_the_order_of_their_numbers_and_those_not_on_leetcode_last():
    entries = [{**ENTRY, "slug": f"p{number}", "judge": {**JUDGE, "number": number}} for number in (1000, 101, 999)]
    entries += [{**without(ENTRY, "leetcode_id"), "judge": {**without(JUDGE, "number"), "extra_id": number}} for number in (2, 1)]
    problems = judged(entries)
    assert [problem.label for problem in problems] == ["101", "999", "1000", "x001", "x002"]
    assert problems[0].url and not problems[-1].url


def test_a_judge_cannot_change_whose_it_is():
    assert judged([{**ENTRY, "judge": {**JUDGE, "slug": "3sum"}}])[0].slug == "two-sum"


def test_two_problems_with_one_number_are_refused():
    with pytest.raises(ValueError, match="'two-sum' and '3sum' are both 001"):
        judged([{**ENTRY, "judge": JUDGE}, {**ENTRY, "slug": "3sum", "judge": JUDGE}])


@pytest.mark.parametrize("reference", ["1", "001", "two-sum", "two sum", "Two Sum", "TWO-SUM", "001_two_sum"])
def test_a_problem_can_be_named_many_ways(reference):
    assert find(reference).slug == "two-sum"


@pytest.mark.parametrize("reference", ["172", "lc904", "172_fruit_into_baskets", "lc0904_fruit_into_baskets"])
def test_off_list_problems_go_by_their_number_and_their_leetcode_id(reference):
    assert find(reference).slug == "fruit-into-baskets"


def test_a_problem_of_the_list_goes_by_its_leetcode_id_too():
    assert find("lc146").slug == "lru-cache"


def test_a_problem_without_a_judge_is_not_one_of_ours():
    with pytest.raises(LookupError, match="No problem"):
        find("two-sum-less-than-k")


def test_an_ambiguous_or_unknown_name_says_so():
    with pytest.raises(LookupError, match="several"):
        find("tree")
    with pytest.raises(LookupError, match="No problem"):
        find("no such problem anywhere")
