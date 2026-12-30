"""The line that says a newer version is out, and the lookup behind it."""

import errno
import http.client
import json
import os
import runpy
import socket
import ssl
import time
import urllib.error
import urllib.request

import pytest

from leetkit import notice

HOUR = 60 * 60


@pytest.fixture
def lookups(monkeypatch):
    """A clone at 1.9.0, used by a person at a terminal. The list grows by one for every lookup started."""
    started = []
    monkeypatch.delenv("LEET_NO_UPDATE_CHECK", raising=False)
    monkeypatch.setattr(notice, "release", lambda: "1.9.0")
    monkeypatch.setattr(notice, "is_clone", lambda: True)
    monkeypatch.setattr(notice, "_at_a_terminal", lambda: True)

    def popen(command, **how):
        assert how["start_new_session"] and {how[name] for name in ("stdin", "stdout", "stderr")} == {notice.subprocess.DEVNULL}
        started.append(command)                             # it outlives the terminal, and never writes on it
    monkeypatch.setattr(notice.subprocess, "Popen", popen)
    return started


def status(code):
    return urllib.error.HTTPError("", code, f"status {code}", {}, None)


def known(text=None, hours_ago=0, **found):
    notice.PATH.write_text(json.dumps(found) if text is None else text)
    os.utime(notice.PATH, (time.time() - hours_ago * HOUR,) * 2)


def written():
    return json.loads(notice.PATH.read_text())


def answer(monkeypatch, tmp_path, formula):
    (tmp_path / "leet-runner.rb").write_text(formula)
    monkeypatch.setattr(notice, "FORMULA", (tmp_path / "leet-runner.rb").as_uri())


def fail(monkeypatch, problem):
    def urlopen(address, timeout):
        raise problem
    monkeypatch.setattr(urllib.request, "urlopen", urlopen)


# ---- what is said

@pytest.mark.parametrize("latest, told", [("1.10.0", True), ("1.9.1", True), ("2.0.0", True), ("1.9.0", False), ("1.8.5", False)])
def test_only_a_newer_version_is_announced(lookups, capsys, latest, told):
    known(latest=latest)
    notice.announce("check")
    said = capsys.readouterr()
    assert said.out == "" and (f"leet-runner {latest} is out, you have 1.9.0" in said.err) == told
    assert told or said.err == ""


@pytest.mark.parametrize("silence", ["update", "variable", "no terminal", "a copy that cannot update"])
def test_when_nothing_is_said_or_looked_up(lookups, monkeypatch, capsys, silence):
    known(hours_ago=25, latest="2.0.0", fault="broken")
    if silence == "variable":
        monkeypatch.setenv("LEET_NO_UPDATE_CHECK", "1")
    elif silence == "no terminal":
        monkeypatch.setattr(notice, "_at_a_terminal", lambda: False)
    elif silence == "a copy that cannot update":
        monkeypatch.setattr(notice, "is_clone", lambda: False)
    notice.announce("update" if silence == "update" else "list")
    assert lookups == [] and capsys.readouterr().err == ""


@pytest.mark.parametrize("output, errors", [(True, True), (True, False), (False, True), (False, False), (None, True), (True, None)])
def test_a_terminal_is_where_both_outputs_go(monkeypatch, capsys, output, errors):
    for name, terminal in (("stdout", output), ("stderr", errors)):
        if terminal is None:                                # closed: leet check 1 2>&-
            monkeypatch.setattr(f"sys.{name}", None)
        else:
            monkeypatch.setattr(f"sys.{name}.isatty", lambda terminal=terminal: terminal)
    assert notice._at_a_terminal() == bool(output and errors)


@pytest.mark.parametrize("words", [["update"], ["check", "two-sum"], []])
def test_every_command_ends_with_it_and_keeps_its_exit_code(monkeypatch, words):
    after = []
    monkeypatch.setattr("sys.argv", ["leet", *words])
    monkeypatch.setattr("leetkit.cli.main", lambda: 7)
    monkeypatch.setattr("leetkit.migrate.bring_in_old_work", lambda: None)
    monkeypatch.setattr("leetkit.migrate.rename_off_list_folders", lambda: None)
    monkeypatch.setattr(notice, "announce", after.append)
    with pytest.raises(SystemExit) as end:
        runpy.run_module("leetkit", run_name="__main__")
    assert end.value.code == 7 and after == [words[0] if words else ""]


# ---- when it is looked up

def test_the_lookup_starts_once_a_day(lookups, capsys):
    notice.announce("list")                                 # never looked up yet
    notice.announce("list")
    assert len(lookups) == 1 and capsys.readouterr().err == ""
    known(hours_ago=23, latest="1.9.0")
    notice.announce("list")
    assert len(lookups) == 1
    known(hours_ago=25, latest="1.10.0")                    # what is known is still told
    notice.announce("list")
    notice.announce("list")
    assert len(lookups) == 2 and capsys.readouterr().err.count("1.10.0 is out") == 2


def test_a_date_ahead_does_not_stop_the_lookups(lookups):
    known(hours_ago=-1000, latest="1.9.0")
    notice.announce("list")
    assert len(lookups) == 1


@pytest.mark.parametrize("text", ["", '{"latest": "1.', "null", '{"latest": 9}', '{"latest": "v9.0.0"}'])
def test_a_damaged_file_is_told_once_and_replaced(lookups, capsys, text):
    known(text)
    notice.announce("list")
    assert str(notice.PATH) in capsys.readouterr().err and len(lookups) == 1
    notice.announce("list")
    assert capsys.readouterr().err == "" and len(lookups) == 1


def test_a_workspace_that_cannot_be_written_is_told(lookups, capsys):
    notice.PATH.parent.chmod(0o555)
    try:
        notice.announce("list")
    finally:
        notice.PATH.parent.chmod(0o755)
    assert "cannot be looked up" in capsys.readouterr().err and lookups == []


# ---- the lookup

def test_the_version_is_read_from_the_formula(monkeypatch, tmp_path):
    answer(monkeypatch, tmp_path, '  url "https://github.com/zejj42/leet-runner/archive/refs/tags/v1.10.2.tar.gz"\n')
    known(latest="1.9.0", fault="an older one")
    notice.look_up()
    assert written() == {"latest": "1.10.2"} and [path.name for path in notice.PATH.parent.iterdir()] == ["update_check.json"]


@pytest.mark.parametrize("problem", [
    urllib.error.URLError(socket.gaierror(8, "nodename nor servname provided")), urllib.error.URLError(ConnectionRefusedError()),
    urllib.error.URLError(OSError(errno.ENETUNREACH, "Network is unreachable")), TimeoutError(), http.client.IncompleteRead(b""),
    urllib.error.URLError(OSError(errno.EHOSTUNREACH, "No route to host")), urllib.error.URLError(ssl.SSLEOFError()), http.client.RemoteDisconnected(),
    status(408), status(429), status(500), status(502), status(503), urllib.error.URLError(OSError("Tunnel connection failed: 503 Unavailable"))],
    ids=lambda problem: repr(problem)[:70])
def test_what_passes_by_itself_is_quiet(lookups, monkeypatch, capsys, problem):
    fail(monkeypatch, problem)
    known(latest="1.10.0")
    notice.look_up()
    assert written() == {"latest": "1.10.0"}
    notice.announce("list")
    assert "1.10.0 is out" in (said := capsys.readouterr().err) and "failed" not in said


@pytest.mark.parametrize("problem", [
    urllib.error.URLError(ssl.SSLCertVerificationError("certificate verify failed")), status(403), status(404),
    urllib.error.URLError(OSError("Tunnel connection failed: 407")), http.client.BadStatusLine("\x05\xff"), http.client.InvalidURL("port")],
    ids=lambda problem: repr(problem)[:70])
def test_what_does_not_pass_is_told_beside_what_is_known(lookups, monkeypatch, capsys, problem):
    fail(monkeypatch, problem)
    known(latest="1.10.0")
    notice.look_up()
    notice.announce("list")
    said = capsys.readouterr().err
    assert "1.10.0 is out" in said and "the last lookup of the newest version failed" in said and notice.FORMULA in said


def test_a_formula_without_a_version_is_told(lookups, monkeypatch, tmp_path, capsys):
    answer(monkeypatch, tmp_path, "class LeetRunner < Formula\nend\n")
    notice.look_up()
    notice.announce("list")
    assert "it names no version" in capsys.readouterr().err


def test_a_socks_proxy_is_told(lookups, monkeypatch, capsys):
    monkeypatch.setenv("https_proxy", "socks5h://127.0.0.1:1080")
    notice.look_up()
    notice.announce("list")
    assert "SOCKS" in capsys.readouterr().err
