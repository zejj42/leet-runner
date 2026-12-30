"""leetcode.json, the list of every LeetCode problem, and the reading of the tables it is made from."""

import json

import pytest

from leetkit import index
from leetkit.catalog import all_problems

HEAD = "## Array\n|  #  | Title | Solution | Time | Space | Difficulty | Tag | Note|\n|---|---|---|---|---|---|---|---|\n"


def row(number="1", title="Two Sum", link="https://leetcode.com/problems/two-sum/", difficulty="Easy", note=""):
    return f"{number} | [{title}]({link}) | [C++](./a.cpp) [Python](./a.py) | _O(\\|E\\|)_ | _O(n)_ | {difficulty} | 🔒 | {note} |\n"


def read(*rows, head=HEAD):
    return index.read_tables([head + "".join(rows)])


@pytest.fixture(scope="module")
def listed():
    return json.loads(index.LIST.read_text())["problems"]


# ---- the list as it is published. Apps in people's hands read it: its place and its fields must not change.

def test_the_list_stays_where_apps_look_for_it_with_the_fields_they_read(listed):
    assert index.LIST == index.ROOT / "leetcode.json"
    assert listed[0] == {"leetcode_id": 1, "title": "Two Sum", "slug": "two-sum", "difficulty": "easy",
                         "topics": ["hash-table"], "judge": True}
    assert {tuple(problem) for problem in listed} == {tuple(listed[0])}


def test_the_list_has_every_problem_once_with_nothing_left_blank(listed):
    assert [problem["leetcode_id"] for problem in listed] == list(range(1, len(listed) + 1)) and len(listed) >= 4156
    assert len({problem["slug"] for problem in listed}) == len(listed)
    assert {problem["difficulty"] for problem in listed} == {"easy", "medium", "hard"}
    for problem in listed:
        assert problem["title"] == " ".join(problem["title"].split()) and "\\" not in problem["title"]
        assert problem["topics"] and set(problem["topics"]) <= set(index._TECHNIQUES.values())


def test_the_problems_marked_as_judged_are_the_ones_with_a_folder(listed):
    ours = {problem.slug: problem for problem in all_problems()}
    assert {p["slug"] for p in listed if p["judge"]} == {slug for slug, p in ours.items() if p.folder.exists()}
    assert {p["slug"]: p["difficulty"] for p in listed if p["slug"] in ours} == {s: p.difficulty for s, p in ours.items()}


def test_every_correction_is_in_the_list(listed):
    by_number = {str(problem["leetcode_id"]): problem for problem in listed}
    for number, fields in json.loads(index.CORRECTIONS.read_text()).items():
        assert {field: by_number[number][field] for field in fields} == {f: right for f, (_, right) in fields.items()}


# ---- reading the tables

def test_a_row_gives_its_name_its_difficulty_and_its_topics():
    assert read(row(number="0001", note="`Sliding Window`, KMP Algorithm, DP")) == {
        1: {"title": "Two Sum", "slug": "two-sum", "difficulty": "easy",
            "topics": ["array", "sliding-window", "dynamic-programming"]}}


@pytest.mark.parametrize("link", ["https://leetcode.com/problems//two-sum/", "http://leetcode.com/problems/two-sum",
                                  "https://leetcode.com/contest/weekly-contest-66/problems/two-sum/"])
def test_the_slug_is_found_in_every_form_a_link_takes(link):
    assert read(row(link=link))[1]["slug"] == "two-sum"


def test_a_problem_in_two_sections_has_the_topics_of_both():
    assert read(row(), "## Greedy\n", row())[1]["topics"] == ["array", "greedy"]


@pytest.mark.parametrize("techniques", ["DFS + BFS", "Prefix Sum. DFS, BFS", "`DFS`, _BFS_", "DFS, Bi-BFS"])
def test_techniques_are_read_however_they_are_joined(techniques):
    assert read(row(note=techniques))[1]["topics"] == ["array", "depth-first-search", "breadth-first-search"]


@pytest.mark.parametrize("other", [{"title": "Three Sum"}, {"difficulty": "Hard"},
                                   {"link": "https://leetcode.com/problems/3sum/"}])
def test_a_problem_listed_twice_differently_is_refused(other):
    with pytest.raises(ValueError, match="1 is listed twice, differently"):
        read(row(), row(**other))


@pytest.mark.parametrize("line", ["7 | Reverse Integer | Easy |\n", row(number="**7**"), row(number="[7]")])
def test_a_row_that_cannot_be_read_is_refused_and_shown(line):
    with pytest.raises(ValueError) as refusal:
        read(line)
    assert str(refusal.value) == f"cannot read this row: {line.rstrip()}"


def test_a_section_without_a_topic_is_refused():
    with pytest.raises(ValueError, match="no topic is known for the section 'Quantum'"):
        read(row(), head="## Quantum\n")


# ---- putting right what the tables have wrong

def test_a_correction_replaces_only_what_it_names():
    problems = read(row(difficulty="Meidum"))
    index.correct(problems, {"1": {"difficulty": [None, "medium"]}})
    assert problems[1] == {"title": "Two Sum", "slug": "two-sum", "difficulty": "medium", "topics": ["array"]}


@pytest.mark.parametrize("correction, complaint", [
    ({"9": {"difficulty": ["easy", "hard"]}}, "correction of 9 is for a problem the tables do not have"),
    ({"1": {"dificulty": ["easy", "hard"]}}, "correction of 1 is for 'dificulty'"),
    ({"1": {"difficulty": ["medium", "hard"]}}, "correction of 1 is out of date: .* was medium .* is now easy"),
])
def test_a_correction_that_does_not_fit_the_tables_is_refused(correction, complaint):
    with pytest.raises(ValueError, match=complaint):
        index.correct(read(row()), correction)


@pytest.mark.parametrize("rows, complaint", [
    ([row(difficulty="Meidum")], "1 Two Sum has no difficulty"),
    ([row(link="https://two-sum/")], "1 Two Sum has no slug"),
    ([row(link="https://leetcode.com/problems/two_sum/")], "1 Two Sum has no slug"),
    ([row(), row(number="3", title="Three Sum")], r"the tables lack \[2\]"),
    ([row(), row(number="2", title="Three Sum")], "1 and 2 have the same slug"),
    ([row()], "of problems.json is not in the tables"),
])
def test_a_list_with_a_gap_is_refused(rows, complaint):
    with pytest.raises(ValueError, match=complaint):
        index.check(read(*rows))


def test_a_difficulty_that_differs_from_problems_json_is_refused(listed):
    problems = {p["leetcode_id"]: {key: p[key] for key in ("title", "slug", "difficulty", "topics")} for p in listed}
    index.check(problems)
    problems[1]["difficulty"] = "hard"
    with pytest.raises(ValueError, match="'two-sum' is easy in problems.json and hard in the tables"):
        index.check(problems)


def test_the_list_is_written_one_problem_a_line(listed):
    problems = {p["leetcode_id"]: {key: p[key] for key in ("title", "slug", "difficulty", "topics")} for p in listed}
    assert index.render(problems) == index.LIST.read_text()


# ---- the command

@pytest.fixture
def tables(listed, tmp_path, monkeypatch):
    """The published list as four pages of tables, one problem a row; what the command writes goes to a file apart."""
    section = {topic: name for name, topic in index._SECTIONS.items()}
    rows = {p["leetcode_id"]: f"## {section['array']}\n" + row(p["leetcode_id"], p["title"].replace("]", ""),
            f"https://leetcode.com/problems/{p['slug']}/", p["difficulty"].capitalize()) for p in listed}
    pages = {page: [rows[n] for n in rows if n % len(index._PAGES) == i] for i, page in enumerate(index._PAGES)}
    monkeypatch.setattr(index, "_download", lambda page: "".join(pages[page]))
    for name, content in (("LIST", index.LIST.read_text()), ("CORRECTIONS", '{"6": {"difficulty": ["medium", "hard"]}}')):
        monkeypatch.setattr(index, name, tmp_path / name)
        (tmp_path / name).write_text(content)
    return pages


def test_the_command_writes_the_corrected_list_and_names_what_is_new(tables, listed, capsys):
    newest = len(listed) + 1
    tables[index._PAGES[0]].append(row(newest, "Brand New", "https://leetcode.com/problems/brand-new/", "Hard"))
    index.main()
    written = json.loads(index.LIST.read_text())["problems"]
    assert [p["title"] for p in written] == [p["title"].replace("]", "") for p in listed] + ["Brand New"]
    assert written[5]["difficulty"] == "hard"
    assert capsys.readouterr().out == f"{newest} problems in LIST\nnew: {newest} Brand New, hard\n"


def test_the_command_leaves_the_list_alone_when_the_newest_problems_are_gone(tables, listed):
    before = index.LIST.read_text()
    newest = len(listed)
    tables[index._PAGES[newest % len(index._PAGES)]].pop()
    with pytest.raises(ValueError, match=rf"the tables no longer have \[{newest}\]"):
        index.main()
    assert index.LIST.read_text() == before


def test_a_page_that_cannot_be_downloaded_is_named(monkeypatch):
    def refuse(address, timeout):
        raise OSError("HTTP Error 404: Not Found")
    monkeypatch.setattr("urllib.request.urlopen", refuse)
    with pytest.raises(OSError, match=r"cannot download https://raw\S+/1001-2000.md: HTTP Error 404"):
        index._download("1001-2000.md")
