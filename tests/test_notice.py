"""The line that says a newer version is out, and the lookup behind it."""

import json
import urllib.error
import urllib.request
from datetime import datetime, timedelta

import pytest

from leetkit import notice


@pytest.fixture
def lookups(monkeypatch):
    """A clone at 1.9.0, used by a person at a terminal. The list grows by one for every lookup started."""
    started = []
    monkeypatch.delenv("LEET_NO_UPDATE_CHECK", raising=False)
    monkeypatch.setattr(notice, "release", lambda: "1.9.0")
    monkeypatch.setattr(notice, "is_clone", lambda: True)
    monkeypatch.setattr(notice, "_at_a_terminal", lambda: True)
    monkeypatch.setattr(notice.subprocess, "Popen", lambda command, **how: started.append(command))
    return started


def known(hours_ago=0, **found):
    checked = datetime.now() - timedelta(hours=hours_ago)
    notice.PATH.write_text(json.dumps({"checked": checked.isoformat(timespec="seconds"), **found}))


@pytest.mark.parametrize("latest, told", [("1.10.0", True), ("1.9.1", True), ("2.0.0", True), ("1.9.0", False), ("1.8.5", False)])
def test_only_a_newer_version_is_announced(lookups, capsys, latest, told):
    known(latest=latest)
    notice.announce("check")
    said = capsys.readouterr()
    assert said.out == "" and (f"leet-runner {latest} is out, you have 1.9.0" in said.err) == told
    assert told or said.err == ""


def test_the_lookup_starts_once_a_day(lookups, capsys):
    notice.announce("list")                                 # never looked up yet
    assert len(lookups) == 1 and capsys.readouterr().err == ""
    known(hours_ago=23, latest="1.9.0")
    notice.announce("list")
    assert len(lookups) == 1
    known(hours_ago=25, latest="1.10.0")                    # what is known is still told
    notice.announce("list")
    assert len(lookups) == 2 and "1.10.0 is out" in capsys.readouterr().err


@pytest.mark.parametrize("silence", ["update", "variable", "no terminal", "a copy that cannot update"])
def test_when_nothing_is_said_or_looked_up(lookups, monkeypatch, capsys, silence):
    known(hours_ago=25, latest="2.0.0")
    if silence == "variable":
        monkeypatch.setenv("LEET_NO_UPDATE_CHECK", "1")
    elif silence == "no terminal":
        monkeypatch.setattr(notice, "_at_a_terminal", lambda: False)
    elif silence == "a copy that cannot update":
        monkeypatch.setattr(notice, "is_clone", lambda: False)
    notice.announce("update" if silence == "update" else "list")
    assert lookups == [] and capsys.readouterr().err == ""


@pytest.mark.parametrize("output, errors", [(True, True), (True, False), (False, True), (False, False)])
def test_a_terminal_is_where_both_outputs_go(monkeypatch, capsys, output, errors):
    monkeypatch.setattr("sys.stdout.isatty", lambda: output)
    monkeypatch.setattr("sys.stderr.isatty", lambda: errors)
    assert notice._at_a_terminal() == (output and errors)


def test_the_version_is_read_from_the_formula(tmp_path, monkeypatch):
    formula = tmp_path / "leet-runner.rb"
    formula.write_text('  url "https://github.com/zejj42/leet-runner/archive/refs/tags/v1.10.2.tar.gz"\n')
    monkeypatch.setattr(notice, "FORMULA", formula.as_uri())
    known(hours_ago=25, latest="1.9.0", broken="an older fault")
    notice.check()
    found = json.loads(notice.PATH.read_text())
    assert found.pop("checked") > (datetime.now() - timedelta(minutes=1)).isoformat() and found == {"latest": "1.10.2"}
    assert [path.name for path in notice.PATH.parent.iterdir()] == ["update_check.json"]


def test_offline_is_quiet_and_keeps_what_was_known(lookups, monkeypatch, capsys):
    def offline(*_, **__):
        raise urllib.error.URLError("no network")
    monkeypatch.setattr(urllib.request, "urlopen", offline)
    known(hours_ago=25, latest="1.9.0")
    notice.check()
    assert json.loads(notice.PATH.read_text())["latest"] == "1.9.0"
    notice.announce("list")
    assert lookups == [] and capsys.readouterr().err == ""


def test_a_formula_that_is_gone_or_unreadable_is_told(lookups, tmp_path, monkeypatch, capsys):
    def gone(*_, **__):
        raise urllib.error.HTTPError(notice.FORMULA, 404, "Not Found", {}, None)
    with monkeypatch.context() as patch:
        patch.setattr(urllib.request, "urlopen", gone)
        notice.check()
    notice.announce("list")
    assert "cannot tell whether a newer version is out" in (said := capsys.readouterr().err) and "404" in said

    (tmp_path / "empty.rb").write_text("class LeetRunner < Formula\nend\n")
    monkeypatch.setattr(notice, "FORMULA", (tmp_path / "empty.rb").as_uri())
    notice.check()
    notice.announce("list")
    assert "names no version" in capsys.readouterr().err
