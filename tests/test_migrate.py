"""Work done before the workspace existed must arrive there whole, and never replace what is there."""

import pytest

from leetkit.migrate import bring_in_old_work


@pytest.fixture
def clone(tmp_path, monkeypatch):
    (tmp_path / ".git").mkdir()
    for name in ("001_two_sum", "030_3sum"):
        (tmp_path / "problems" / name).mkdir(parents=True)
        (tmp_path / "stubs").mkdir(exist_ok=True)
        (tmp_path / "stubs" / f"{name}.py").write_text("stub")
        (tmp_path / "problems" / name / "solution.py").write_text("stub")
    monkeypatch.setattr("leetkit.paths.ROOT", tmp_path)
    monkeypatch.setattr("leetkit.paths.PROBLEMS_DIR", tmp_path / "problems")
    monkeypatch.setattr("leetkit.paths.STUBS_DIR", tmp_path / "stubs")
    return tmp_path


def test_what_you_wrote_moves_and_untouched_stubs_do_not(clone, workspace):
    (clone / "problems" / "001_two_sum" / "solution.py").write_text("mine")
    (clone / "progress.json").write_text("{}")
    (clone / "journal.jsonl").write_text("line\n")
    bring_in_old_work()
    assert (workspace / "001_two_sum" / "solution.py").read_text() == "mine"
    assert (workspace / "progress.json").read_text() == "{}" and (workspace / "journal.jsonl").read_text() == "line\n"
    assert not (workspace / "030_3sum").exists() and not list(clone.glob("problems/*/solution.py"))


def test_nothing_in_the_workspace_is_replaced(clone, workspace):
    old = clone / "problems" / "001_two_sum" / "solution.py"
    old.write_text("older")
    (workspace / "001_two_sum").mkdir()
    (workspace / "001_two_sum" / "solution.py").write_text("newer")
    bring_in_old_work()
    assert (workspace / "001_two_sum" / "solution.py").read_text() == "newer" and old.read_text() == "older"
