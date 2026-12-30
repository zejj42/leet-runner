"""The names in problems.json, of every problem on LeetCode, and the reading of the tables they come from."""

import json

import pytest

from leetkit import index
from leetkit.catalog import all_problems, find

HEAD = "## Array\n|  #  | Title | Solution | Time | Space | Difficulty | Tag | Note|\n|---|---|---|---|---|---|---|---|\n"


def row(number="1", title="Two Sum", link="https://leetcode.com/problems/two-sum/", difficulty="Easy", note=""):
    return f"{number} | [{title}]({link}) | [C++](./a.cpp) [Python](./a.py) | _O(\\|E\\|)_ | _O(n)_ | {difficulty} | 🔒 | {note} |\n"


def read(*rows, head=HEAD):
    return index.read_tables([head + "".join(rows)])


@pytest.fixture(scope="module")
def listed():
    return json.loads(index.LIST.read_text(encoding="utf-8"))["problems"]


def names(entries):
    """What the tables say of these problems: everything but the judge."""
    return {entry["leetcode_id"]: {key: entry[key] for key in ("title", "slug", "difficulty", "topics")} for entry in entries}


# ---- the list as it is published. Apps in people's hands read it: its place and its fields must not change.

def test_the_list_stays_where_apps_look_for_it_with_the_fields_they_read(listed):
    assert index.LIST == index.ROOT / "problems.json"
    assert listed[0] == {"leetcode_id": 1, "title": "Two Sum", "slug": "two-sum", "difficulty": "easy", "topics": ["hash-table"],
                         "judge": {"number": 1, "topic": "array", "list": "First 75", "section": "I · Warm-Up"}}
    fields = ("leetcode_id", "title", "slug", "difficulty", "topics")
    assert {tuple(problem) for problem in listed} == {fields, (*fields, "judge")}


def test_the_list_has_every_problem_once_with_nothing_left_blank(listed):
    assert [problem["leetcode_id"] for problem in listed] == list(range(1, len(listed) + 1)) and len(listed) >= 4156
    assert len({problem["slug"] for problem in listed}) == len(listed)
    assert {problem["difficulty"] for problem in listed} == {"easy", "medium", "hard"}
    for problem in listed:
        assert problem["title"] == " ".join(problem["title"].split()) and "\\" not in problem["title"]
        assert problem["topics"] and set(problem["topics"]) <= set(index._TECHNIQUES.values())


def test_the_problems_with_a_judge_are_the_ones_with_a_folder(listed):
    judged = [find(problem["slug"]).folder for problem in listed if "judge" in problem]
    assert sorted(judged) == sorted(cases.parent for cases in index.ROOT.glob("problems/*/cases.json"))
    assert len(judged) == len(all_problems())


def test_every_correction_is_in_the_list(listed):
    by_number = {str(problem["leetcode_id"]): problem for problem in listed}
    for number, fields in json.loads(index.CORRECTIONS.read_text(encoding="utf-8")).items():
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
])
def test_a_list_with_a_gap_is_refused(rows, complaint):
    with pytest.raises(ValueError, match=complaint):
        index.check(read(*rows))


def test_the_list_is_written_one_problem_a_line(listed):
    assert index.render(listed) == index.LIST.read_text(encoding="utf-8")


# ---- keeping what was written by hand

def test_new_names_leave_the_judges_as_they_were(listed):
    renamed = names(listed)
    renamed[1]["topics"], renamed[6]["difficulty"] = ["array"], "hard"
    merged = index.merge(listed, renamed)
    assert merged[0] == {**listed[0], "topics": ["array"]} and merged[5] == {**listed[5], "difficulty": "hard"}
    assert merged[1:5] == listed[1:5] and merged[6:] == listed[6:]


def test_a_problem_that_is_not_on_leetcode_stays(listed):
    ours = {"title": "Ours", "slug": "ours", "difficulty": "easy", "topics": ["array"], "judge": {"extra_id": 1}}
    assert index.merge([*listed, ours], names(listed)) == [*listed, ours]


@pytest.mark.parametrize("field, was, now", [("title", "Two Sum", "Sum of Two"), ("slug", "two-sum", "sum-of-two"),
                                             ("difficulty", "easy", "hard")])
def test_a_change_to_what_a_judged_problem_has_in_its_folder_is_refused(listed, field, was, now):
    renamed = names(listed)
    renamed[1][field] = now
    with pytest.raises(ValueError, match=f"the {field} of 1 is '{was}' here and '{now}' in the tables"):
        index.merge(listed, renamed)


@pytest.mark.parametrize("change, complaint", [
    ({"jugde": {}}, "'zigzag-conversion' has a field that is not known, jugde"),
    ({"judge": {"nubmer": 1}}, "'zigzag-conversion' has a field that is not known, nubmer"),
    ({"judge": True}, "the judge of 'zigzag-conversion' is True"),
    ({"leetcode_id": None}, "the leetcode_id of 'zigzag-conversion' is None"),
    ({"leetcode_id": "6"}, "the leetcode_id of 'zigzag-conversion' is '6'"),
])
def test_an_entry_that_would_lose_something_is_refused(listed, change, complaint):
    with pytest.raises(ValueError, match=f"problems.json: {complaint}"):
        index.check_list([*listed[:5], {**listed[5], **change}, *listed[6:]])


def test_a_list_that_is_not_one_of_problems_is_refused():
    with pytest.raises(ValueError, match="problems.json: '1' is not a problem"):
        index.check_list({"1": {}})


def test_the_list_as_it_is_and_a_problem_not_on_leetcode_are_accepted(listed):
    index.check_list([*listed, {"title": "Ours", "slug": "ours", "difficulty": "easy", "topics": ["array"],
                                "judge": {"extra_id": 1, "topic": "array", "list": "Off-list", "section": ""}}])


def test_a_number_that_is_listed_twice_is_refused(listed):
    with pytest.raises(ValueError, match="problems.json has 6 twice"):
        index.merge([{**listed[5], "judge": {}}, *listed], names(listed))


# ---- the command

@pytest.fixture
def tables(listed, tmp_path, monkeypatch):
    """The published list as four pages of tables, one problem a row; what the command writes goes to a file apart."""
    section = {topic: name for name, topic in index._SECTIONS.items()}
    rows = {p["leetcode_id"]: f"## {section['array']}\n" + row(p["leetcode_id"], p["title"],
            f"https://leetcode.com/problems/{p['slug']}/", p["difficulty"].capitalize()) for p in listed}
    pages = {page: [rows[n] for n in rows if n % len(index._PAGES) == i] for i, page in enumerate(index._PAGES)}
    monkeypatch.setattr(index, "_download", lambda page: "".join(pages[page]))
    for name, content in (("LIST", index.render(listed)), ("CORRECTIONS", '{"6": {"difficulty": ["medium", "hard"]}}')):
        monkeypatch.setattr(index, name, tmp_path / name)
        (tmp_path / name).write_text(content, encoding="utf-8")
    return pages


def test_the_command_writes_the_corrected_list_and_names_what_is_new(tables, listed, capsys):
    newest = len(listed) + 1
    tables[index._PAGES[0]].append(row(newest, "Brand New", "https://leetcode.com/problems/brand-new/", "Hard"))
    index.main()
    written = json.loads(index.LIST.read_text(encoding="utf-8"))["problems"]
    assert [p["title"] for p in written] == [p["title"] for p in listed] + ["Brand New"]
    assert [p.get("judge") for p in written] == [p.get("judge") for p in listed] + [None]
    assert written[5]["difficulty"] == "hard"
    said = capsys.readouterr().out.splitlines()
    assert said[0] == f"{newest} problems in LIST" and said[-1] == f"new: {newest} Brand New, hard"
    assert "changed: 6 Zigzag Conversion, hard" in said


def test_the_command_leaves_the_list_alone_when_the_newest_problems_are_gone(tables, listed):
    before = index.LIST.read_text(encoding="utf-8")
    newest = len(listed)
    tables[index._PAGES[newest % len(index._PAGES)]].pop()
    with pytest.raises(ValueError, match=rf"the tables no longer have \[{newest}\]"):
        index.main()
    assert index.LIST.read_text(encoding="utf-8") == before


def test_the_command_leaves_the_list_alone_when_a_new_problem_or_a_judge_is_wrong(tables, listed):
    newest = len(listed) + 1
    tables[index._PAGES[0]].append(row(newest, "Brand New", "https://leetcode.com/problems/brand-new/", "Meidum"))
    before = index.LIST.read_text(encoding="utf-8")
    with pytest.raises(ValueError, match=f"{newest} Brand New has no difficulty"):
        index.main()
    assert index.LIST.read_text(encoding="utf-8") == before

    tables[index._PAGES[0]].pop()
    before = index.render([{**listed[0], "judge": {"number": 1}}, *listed[1:]])
    index.LIST.write_text(before, encoding="utf-8")
    with pytest.raises(ValueError, match="the judge of 'two-sum' has no topic"):
        index.main()
    assert index.LIST.read_text(encoding="utf-8") == before


def test_a_list_that_cannot_be_written_whole_is_not_written(tables, monkeypatch):
    before = index.LIST.read_text(encoding="utf-8")
    write = type(index.LIST).write_text

    def full(path, text, **options):
        write(path, text[:1000], **options)
        raise OSError("No space left on device")
    monkeypatch.setattr(type(index.LIST), "write_text", full)
    with pytest.raises(OSError, match="No space left"):
        index.main()
    assert index.LIST.read_text(encoding="utf-8") == before
    assert not list(index.LIST.parent.glob("*.new"))


def test_a_page_that_cannot_be_downloaded_is_named(monkeypatch):
    def refuse(address, timeout):
        raise OSError("HTTP Error 404: Not Found")
    monkeypatch.setattr("urllib.request.urlopen", refuse)
    with pytest.raises(OSError, match=r"cannot download https://raw\S+/1001-2000.md: HTTP Error 404"):
        index._download("1001-2000.md")
