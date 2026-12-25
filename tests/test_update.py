"""leet update, and the version it reports."""

import re
import subprocess

import pytest

from leetkit import cli, update
from leetkit.version import version

from helpers import git


@pytest.fixture
def clone(tmp_path, monkeypatch):
    """A clone of a small repo that has one problem. `origin` beside it is where the next commits go."""
    origin, clone = tmp_path / "origin", tmp_path / "clone"
    (origin / "problems" / "001_two_sum").mkdir(parents=True)
    (origin / "pyproject.toml").write_text('[project]\nversion = "1.2.3"\n')
    (origin / "problems" / "001_two_sum" / "cases.json").write_text('{\n  "cases": [\n    1\n  ]\n}\n')
    git(origin, "init", "-q", "-b", "main"); git(origin, "add", "-A"); git(origin, "commit", "-qm", "one")
    subprocess.run(["git", "clone", "-q", str(origin), str(clone)], check=True)
    monkeypatch.setattr("leetkit.paths.ROOT", clone)
    monkeypatch.setattr(update, "ROOT", clone)
    monkeypatch.setattr(update, "PROBLEMS_DIR", clone / "problems")
    return clone


def test_update_brings_new_problems_and_keeps_the_cases_you_changed(clone, monkeypatch, capsys):
    origin = clone.parent / "origin"
    cases = clone / "problems" / "001_two_sum" / "cases.json"
    cases.write_text('{\n  "cases": [\n    1,\n    "mine"\n  ]\n}\n')
    (origin / "problems" / "003_merge_two_sorted_lists").mkdir()
    (origin / "problems" / "003_merge_two_sorted_lists" / "cases.json").write_text("{}")
    git(origin, "add", "-A"); git(origin, "commit", "-qm", "two")
    again = []
    monkeypatch.setattr(update, "_setup_again", lambda: again.append(True) or 0)

    assert cli.main(["update"]) == 0
    said = capsys.readouterr().out
    assert re.search(r"Updated  1\.2\.3 \(\w+\) → 1\.2\.3 \(\w+\)", said) and "· two" in said
    assert "003_merge_two_sorted_lists" in said and again == [True]          # the clone has no kit to look the title up with
    assert (clone / "problems" / "003_merge_two_sorted_lists" / "cases.json").exists() and '"mine"' in cases.read_text()

    assert cli.main(["update"]) == 0 and "Already up to date" in capsys.readouterr().out and again == [True]


def test_a_homebrew_install_leaves_updating_to_homebrew(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("leetkit.paths.ROOT", tmp_path)
    assert cli.main(["update"]) == 2 and "brew upgrade leet-runner" in capsys.readouterr().err


def test_the_version_is_the_release_and_in_a_clone_the_commit_too(clone, tmp_path):
    assert re.fullmatch(r"1\.2\.3 \(\w+\)", version(clone))
    (tmp_path / "pyproject.toml").write_text('[project]\nversion = "1.2.3"\n')
    assert version(tmp_path) == "1.2.3"
