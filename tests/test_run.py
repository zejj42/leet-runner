"""Judging a whole folder: the verdict, ▶ on a solution.py, and what gets noted as solved."""

import textwrap

from leetkit import cli, progress
from leetkit.catalog import find
from leetkit.run import judge_and_report, judge_folder, report

from helpers import ADD, problem, run_as_script, workspace_problem

RIGHT = "class Solution:\n    def add(self, a, b): return a + b"
WRONG = "class Solution:\n    def add(self, a, b): return a - b"


def test_judging_stops_at_the_first_case_that_fails_and_counts_what_passed_before_it(tmp_path):
    spec = {**ADD, "cases": [{"name": "one", "args": [1, 1], "expected": 2}, {"name": "two", "args": [2, 2], "expected": 5},
                             {"name": "three", "args": [3, 3], "expected": 7}, {"name": "big", "args": [4, 4], "expected": 8, "large": True}]}
    folder = problem(tmp_path, "class Solution:\n    def add(self, a, b): return a + b", spec)
    result = judge_folder(folder)                                  # the large cases count too, as on LeetCode
    assert (result.verdict, result.passed, result.total, result.case) == ("Wrong Answer", 1, 4, "two")


TWO_SUM = """
    class Solution:
        def twoSum(self, nums, target):
            {}
"""


def test_running_a_solution_file_of_the_workspace_judges_it():
    two_sum = find("two-sum")
    two_sum.solution.parent.mkdir()
    two_sum.solution.write_text(textwrap.dedent(TWO_SUM.format("return [0, 1]")))
    out = run_as_script(two_sum.solution).stdout
    assert "Two Sum   Wrong Answer   1 / " in out and "Output      [0, 1]" in out and "Expected    [1, 2]" in out

    two_sum.solution.write_text(textwrap.dedent(TWO_SUM.format("return nums[0] / 0")))
    out = run_as_script(two_sum.solution).stdout
    assert "Runtime Error   0 / " in out and "ZeroDivisionError: division by zero     line 4" in out
    assert "Last input  nums = [2, 7, 11, 15]" in out


def test_other_files_are_left_alone(tmp_path, workspace):
    (workspace / "001_two_sum").mkdir()
    for file in (workspace / "001_two_sum" / "other.py", tmp_path / "solution.py"):
        file.write_text("print('hello')")
        assert run_as_script(file).stdout == "hello\n"


def test_an_accepted_problem_is_marked_solved_in_the_list_and_stays_so(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("leetkit.catalog.PROBLEMS_DIR", tmp_path)
    judge_and_report(workspace_problem("two-sum", WRONG, ADD))
    assert progress.solves() == {}                                          # a wrong answer is no stroke
    judge_and_report(workspace_problem("two-sum", RIGHT, ADD))
    first = progress.solves()
    assert first == {"two-sum": 1}
    judge_and_report(workspace_problem("two-sum", WRONG, ADD))
    assert progress.solves() == first                                       # a later wrong answer takes nothing away
    capsys.readouterr()
    assert cli.main(["list"]) == 0
    said = capsys.readouterr().out
    assert "一  001     Two Sum" in said and "1 of 1 solved" in said


def test_cases_of_your_own_are_judged_after_the_problems(tmp_path, monkeypatch):
    monkeypatch.setattr("leetkit.catalog.PROBLEMS_DIR", tmp_path)
    added = workspace_problem("two-sum", RIGHT, ADD)
    (added.solution.parent / "cases.json").write_text('{"cases": [{"name": "mine", "args": [1, 1], "expected": 3}]}')
    result = judge_folder(added.folder, added.solution)
    assert (result.verdict, result.case, result.passed, result.total) == ("Wrong Answer", "mine", 1, 2)


def test_prints_are_shown_with_the_case_they_belong_to(tmp_path):
    spec = {**ADD, "cases": [{"name": "one", "args": [1, 1], "expected": 2}, {"name": "two", "args": [2, 2], "expected": 5},
                             {"name": "three", "args": [3, 3], "expected": 6}]}
    folder = problem(tmp_path, "class Solution:\n    def add(self, a, b):\n        print('adding', a)\n        print('and', b)\n        return a + b", spec)
    said = report("Add", judge_folder(folder)).split("\n")
    assert said[0].startswith("Add   Wrong Answer   1 / 3") and "  two" in said
    assert said.index("  Stdout      adding 2") == said.index("              b = 2") + 1          # after the input
    assert said.index("              and 2") + 1 == said.index("  Output      4")               # before the output
    assert not any("adding 1" in row or "adding 3" in row for row in said)                       # only the failing case's

    spec["cases"][1]["expected"] = 4
    folder = problem(tmp_path, "class Solution:\n    def add(self, a, b):\n        print('adding', a)\n        print('and', b)\n        return a + b", spec)
    said = report("Add", judge_folder(folder)).split("\n")
    assert said[0].startswith("Add   Accepted   3 / 3") and said[2:] == ["  one", "  Stdout      adding 1", "              and 1"]

    quiet = problem(tmp_path, "class Solution:\n    def add(self, a, b): return a + b", spec)
    assert len(report("Add", judge_folder(quiet)).split("\n")) == 1                              # no prints, one line

    noisy = problem(tmp_path, "class Solution:\n    def add(self, a, b):\n        for n in range(100): print(n)\n        return 0", spec)
    assert "... and 70 more lines" in report("Add", judge_folder(noisy))


def test_state_kept_on_the_class_leaks_from_case_to_case_as_it_would_on_leetcode(tmp_path):
    spec = {"class": "Bag", "cases": [{"name": "first", "ops": ["Bag", "put", "size"], "args": [[], [1], []], "expected": [None, None, 1]},
                                      {"name": "second", "ops": ["Bag", "put", "size"], "args": [[], [2], []], "expected": [None, None, 1]}]}
    folder = problem(tmp_path, """
        class Bag:
            items = []                                  # shared by every Bag: the slip
            def put(self, x): self.items.append(x)
            def size(self): return len(self.items)
        """, spec)
    result = judge_folder(folder)
    assert (result.verdict, result.case, result.passed) == ("Wrong Answer", "second", 1)


def test_a_stroke_is_earned_by_a_new_solve_not_by_checking_again(tmp_path, monkeypatch, capsys):
    import datetime
    monkeypatch.setattr("leetkit.catalog.PROBLEMS_DIR", tmp_path)
    two_sum = workspace_problem("two-sum", RIGHT, ADD)

    class Day(datetime.date):
        now = datetime.date(2026, 9, 21)
        @classmethod
        def today(cls): return cls.now
    monkeypatch.setattr(progress, "date", Day)

    judge_and_report(two_sum); judge_and_report(two_sum)
    assert progress.solves() == {"two-sum": 1}                              # the same day, the same code: one stroke
    two_sum.solution.write_text(RIGHT + "  # tidied"); judge_and_report(two_sum)
    assert progress.solves() == {"two-sum": 1}                              # the same day, other code: still one
    Day.now = datetime.date(2026, 9, 22)
    judge_and_report(two_sum)
    assert progress.solves() == {"two-sum": 1}                              # a new day, but the code that already counted
    two_sum.solution.write_text(RIGHT + "  # written again"); judge_and_report(two_sum)
    assert progress.solves() == {"two-sum": 2}                              # a new day and new code: a second stroke
    progress.note_reset("two-sum"); judge_and_report(two_sum)
    assert progress.solves() == {"two-sum": 3}                              # solved again after a reset, even the same day

    for _ in range(4):
        progress.note_reset("two-sum"); judge_and_report(two_sum)
    capsys.readouterr()
    assert cli.main(["list"]) == 0
    assert "正  001     Two Sum" in capsys.readouterr().out                     # seven solves: the whole 正, and it stays
    assert [cli._strokes(n, terminal=False) for n in range(7)] == ["　", "一", "丅", "下", "止", "正", "正"]
    assert cli._strokes(2, terminal=True) == "\033[1;32m丅\033[0m" and cli._strokes(0, terminal=True) == "　"
    monkeypatch.delenv("LEET_TALLY"); monkeypatch.setenv("TERM", "linux")           # the text console cannot draw Chinese
    assert cli._strokes(3, terminal=False) == "3 "
    monkeypatch.setenv("TERM", "xterm-256color"); monkeypatch.setenv("LEET_TALLY", "plain")
    assert cli._strokes(9, terminal=False) == "5 "


def test_the_older_progress_file_reads_as_one_solve_each(journal_file):
    import datetime
    progress.PATH.write_text('{"two-sum": "%s", "3sum": "2020-01-01"}' % datetime.date.today().isoformat())
    assert progress.solves() == {"two-sum": 1, "3sum": 1}
    assert progress.mark_solved("two-sum", "abc") is False                  # the same day: nothing new
    assert progress.mark_solved("3sum", "abc") is False                     # an older mark: its code is only put on record
    assert progress.mark_solved("3sum", "abc, written again") is True       # another day, other code: a second stroke
    assert progress.solves() == {"two-sum": 1, "3sum": 2}


def test_the_run_button_says_what_is_wrong_with_the_list(tmp_path, monkeypatch):
    (tmp_path / "problems.json").write_text('{"problems": [{"leetcode_id": 1, "slug": "two-sum", "judge": true}]}')
    (tmp_path / "solution.py").write_text("print('hello')\n")
    monkeypatch.setenv("LEET_ROOT", str(tmp_path))
    ran = run_as_script(tmp_path / "solution.py")
    assert ran.stdout == "hello\n" and ran.returncode == 0
    assert ran.stderr == "leet: this file cannot be judged. problems.json: the judge of 'two-sum' is True, not an object\n"
