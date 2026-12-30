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


@pytest.fixture
def homebrew(tmp_path, monkeypatch):
    """A Homebrew install at 1.0.0, at the address that stays the same: a link to the version's own folder."""
    for number, folders in (("1.0.0", ["001_two_sum"]), ("1.1.0", ["001_two_sum", "030_3sum"])):
        kit = tmp_path / "Cellar" / "leet-runner" / number
        kit.mkdir(parents=True)
        (kit / "pyproject.toml").write_text(f'[project]\nversion = "{number}"\n')
        for name in folders:
            (kit / "problems" / name).mkdir(parents=True)
            (kit / "problems" / name / "cases.json").write_text("{}")
    opt = tmp_path / "opt"
    opt.symlink_to(tmp_path / "Cellar" / "leet-runner" / "1.0.0")
    monkeypatch.setattr("leetkit.paths.ROOT", opt)
    monkeypatch.setattr(update, "ROOT", opt)
    monkeypatch.setattr(update, "PROBLEMS_DIR", opt / "problems")
    monkeypatch.setattr(update.shutil, "which", lambda name: "/brew")
    return opt


def test_a_homebrew_install_is_updated_by_homebrew(homebrew, monkeypatch, capsys):
    ran = []

    def brew(command, cwd):
        ran.append(command)
        if command[1] == "upgrade":
            homebrew.unlink()
            homebrew.symlink_to(homebrew.parent / "Cellar" / "leet-runner" / "1.1.0")
        return 0
    monkeypatch.setattr(update.subprocess, "call", brew)
    assert cli.main(["update"]) == 0
    said = capsys.readouterr().out
    assert ran == [["/brew", "update", "--quiet"], ["/brew", "upgrade", "leet-runner"]]
    assert "Updated  1.0.0 → 1.1.0" in said and "030_3sum" in said and "001_two_sum" not in said

    monkeypatch.setattr(update.subprocess, "call", lambda command, cwd: 0)
    assert cli.main(["update"]) == 0 and "Already up to date, at 1.1.0" in capsys.readouterr().out


def test_setup_runs_quietly_after_homebrew_removed_the_folder_this_runs_in(homebrew, tmp_path, monkeypatch, capfd):
    (homebrew / "leet").write_text(f'#!/usr/bin/env bash\necho "$1" > "{tmp_path}/ran"\n')
    (homebrew / "leet").chmod(0o755)
    (tmp_path / "removed").mkdir()
    monkeypatch.chdir(tmp_path / "removed")
    (tmp_path / "removed").rmdir()
    assert update._setup_again() == 0
    assert (tmp_path / "ran").read_text() == "setup\n" and capfd.readouterr().err == ""


def test_a_failed_or_missing_homebrew_is_reported(homebrew, monkeypatch, capsys):
    monkeypatch.setattr(update.subprocess, "call", lambda command, cwd: 1)
    assert cli.main(["update"]) == 1 and "Not updated: brew update" in capsys.readouterr().out
    monkeypatch.setattr(update.shutil, "which", lambda name: None)
    assert cli.main(["update"]) == 2 and "not on your PATH" in capsys.readouterr().err


def test_a_copy_from_elsewhere_says_it_cannot_update(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("leetkit.paths.ROOT", tmp_path)
    assert cli.main(["update"]) == 2 and "neither git clone nor Homebrew" in capsys.readouterr().err


def test_the_version_is_the_release_and_in_a_clone_the_commit_too(clone, tmp_path):
    assert re.fullmatch(r"1\.2\.3 \(\w+\)", version(clone))
    (tmp_path / "pyproject.toml").write_text('[project]\nversion = "1.2.3"\n')
    assert version(tmp_path) == "1.2.3"
