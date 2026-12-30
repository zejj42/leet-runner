# leet-runner

A local judge for LeetCode problems, driven from the command line. Python 3.11+, macOS or Linux.

## Install

    brew install zejj42/tap/leet-runner

Or from source:

    git clone https://github.com/zejj42/leet-runner.git
    cd leet-runner
    ./leet setup

`setup` links `leet` into `~/.local/bin` and gets VS Code ready. Nothing else is installed.

## Your files

Solutions, progress and the journal are kept in `~/leet`, apart from the program: updating or uninstalling never
touches them. Set `LEET_HOME` to keep them somewhere else.

    ~/leet/
      001_two_sum/
        solution.py     your code, created the first time you use the problem
        cases.json      optional: cases of your own, {"cases": [...]}, judged after the problem's
      progress.json     your solves
      journal.jsonl     every command you ran
      update_check.json the newest version, looked up once a day

## Usage

    leet list               every problem in the repo: its solves as 正 growing a stroke per solve (一 丅 下 止 正), difficulty, category, "extra" if outside the 169 with less (space: next page, q: quit)
    leet read <problem>     show the problem's statement
    leet code <problem>     edit the problem's solution.py in Neovim (vim if nvim is not installed)
    leet check <problem>     judge your solution.py
    leet reset <problem>    restore that problem's solution.py to its empty stub; its solves stay
    leet reset --all        the same for every problem
    leet startover <problem>   restore its solution.py and forget its solves
    leet startover --all    restore every solution.py and forget every solve

`reset` and `startover` say what they are about to erase and ask before doing it. A command run without what it
needs prints what it takes.
    leet open <problem>     open the statement and solution.py in VS Code (needs a desktop session)
    leet setup              get VS Code ready to judge; from source, link the leet command too
    leet update             get the newest problems and kit, with git or Homebrew, whichever installed them; says what is new
    leet --version          the release; from source, the commit too

Once a day, in the background, `leet` looks up the newest version, and says so after a command when yours is older.
Both happen only when the output goes to a terminal, and never with `LEET_NO_UPDATE_CHECK=1`.

`<problem>` is any of:

| Form | Example |
|---|---|
| LeetCode slug | `two-sum` |
| number on the list | `1` |
| words of the title | `two sum` |

Write the solution with `leet code`, or in any editor, then:

    $ leet read two-sum
    $ leet code two-sum
    $ leet check two-sum
    Two Sum   Accepted   15 / 15 testcases passed   4 ms

    $ leet check two-sum
    Two Sum   Wrong Answer   1 / 15 testcases passed

      example 2
      Input       nums = [3, 2, 4]
                  target = 6
      Stdout      looking at 3
                  looking at 2
      Output      [0, 1]
      Expected    [1, 2]

Judging stops at the first failing case. `Stdout` is what your `print` calls wrote during the case shown: the
failing one, or, when everything passed, the first.

| Verdict | Meaning |
|---|---|
| `Accepted` | every case passed |
| `Wrong Answer` | the output differs from the expected one |
| `Runtime Error` | the solution raised; the exception and its line are shown |
| `Time Limit Exceeded` | a case ran longer than 2 s (10 s for a large case) |
| `Not started` | the method still raises `NotImplementedError` |

Exit codes: `0` Accepted or Not started, `1` any other verdict, `2` unknown problem or bad usage.

Solves are kept in `progress.json`. `leet list` writes 正 a stroke per solve: 一, 丅, 下, 止, then 正, which stays. An
Accepted counts as a new solve when it is the first, the first since `leet reset`, or the first on a new day with
different code; checking the same solution again adds nothing. On the Linux text console, which has no Chinese
characters, the number of solves is shown instead; `LEET_TALLY=plain` or `LEET_TALLY=cjk` forces either.

Every invocation is appended to `journal.jsonl`, one JSON object per line:

    {"at": "2026-09-21T17:30:59", "command": "check", "args": ["two-sum"], "exit": 0, "problem": "two-sum", "verdict": "Accepted", "passed": 15, "total": 15, "ms": 3}

## Problem folder

    problems/001_two_sum/
      README.md       statement
      cases.json      test cases
      large_*.json.gz data of cases too big to keep inline
      random.json.gz  a batch of small random inputs, answers from a reference solution kept outside the repo, gzipped

## cases.json

    {
      "function": "twoSum",
      "params": [{"name": "nums", "type": "integer[]"}, {"name": "target", "type": "integer"}],
      "returns": "integer[]",
      "compare": "unordered",
      "cases": [
        {"name": "example 1", "args": [[2, 7, 11, 15], 9], "expected": [0, 1]}
      ]
    }

Add a case by adding a line to `cases`.

| Key | Values |
|---|---|
| `compare` | `exact` (default), `unordered`, `unordered_nested`, `float`, `any_of` (`expected` lists every right answer) |
| `time_limit` | seconds per case, default 2 |
| `returns: "void"` + `output_param: 0` | judge the argument the method changed in place |
| param type `ListNode`, `TreeNode`, `Node` | built from LeetCode's notation: `[1, 2, 3]`, `[1, null, 2]`, and for a graph `[[2], [1]]` |
| param type or `returns`: `node of root` | the node with that value in the tree `root`; returned, it must be one of that tree's own nodes |
| `returns: "copy of node"` | equal to the graph `node`, sharing no node with it |
| param type `hidden` | not passed to the method; for `provided.py` |
| param type `cycle position` | not passed to the method; links the tail of the preceding list to that index (`-1`: none) |
| case `"large": true` | five times the time limit |
| case `"file": "large_input.json.gz"` | `args` and `expected` are read from that file (gzipped, or plain `.json`) |
| case `"batch": true` with `"file"` | the file holds many small cases, `{"cases": [{"args", "expected"}, ...]}`, named `<name> 1`, `<name> 2`, ... |
| `"round_trip": ["serialize", "deserialize"]` with `class` | the second method, on a new instance, must undo the first, which returns a string |
| `"class": "LRUCache"` instead of `function` | design problems; cases carry `ops`, `args`, `expected` |

A `check.py` next to `cases.json` overrides `compare`: `check(args: dict, result, expected) -> bool | str`
(a string is the reason the answer is wrong). For random answers, `leetkit.checks.follows_weights` compares picks to
their odds. Randomness is seeded, so the same code always gets the same verdict.

A `provided.py` supplies the functions LeetCode does, such as `isBadVersion`: `provide(args: dict) -> dict` returns
them by name.

## problems.json

Every problem on LeetCode by name, one per line. Those with a `judge` can be solved here, and are the only ones `leet`
knows:

    {"leetcode_id": 1, "title": "Two Sum", "slug": "two-sum", "difficulty": "easy", "topics": ["hash-table"], "judge": {"number": 1, "topic": "array", "list": "First 75", "section": "I · Warm-Up"}}
    {"leetcode_id": 6, "title": "Zigzag Conversion", "slug": "zigzag-conversion", "difficulty": "medium", "topics": ["string"]}

Apps read the file from the `main` branch to look problems up, so its path and these fields stay as they are.
To add a problem to solve here, write its `judge` by hand, then run `python -m leetkit.scaffold <slug>`. Numbers 1 to 169
are places on the Grind 169 chart, and the others count on from there.

`python -m leetkit.index` brings the names up to date, keeps every `judge`, and says what is new or changed. The names
come from [kamyu104/LeetCode-Solutions](https://github.com/kamyu104/LeetCode-Solutions), whose difficulties are
sometimes out of date: compare those of the new problems with [doocs/leetcode](https://github.com/doocs/leetcode), and
put what is wrong in `leetkit/index_corrections.json` as `{"number": {"field": [in the tables, right]}}`. Licenses are
in `THIRD_PARTY_NOTICES.md`.

## IDE support

VS Code, optional. The workspace recommends the Python and Code Runner extensions.

- ▶ on a `solution.py` judges it; the verdict appears, coloured, in the Output panel.
- F5 judges it under the debugger.
- ⇧⌘V previews a statement, styled by `vscode/workspace/markdown.css`.

`leet open` prepares `~/leet` for VS Code the first time. ▶ works through a `.pth` file in `~/leet/.venv`: when that
Python runs the `solution.py` of a problem, `leetkit/autorun.py` judges it on exit. Verdict colours come from
`vscode/verdict-colours`, a grammar-only extension installed along with it.

## Layout

    leet                 launcher (bash)
    problems.json        every LeetCode problem by name, and which of them can be solved here
    problems/            one folder per problem
    vscode/              the settings and the colour extension given to VS Code
    leetkit/
      cli.py             the leet commands
      paths.py           where the kit is, and where your files are
      update.py          leet update
      notice.py          says when a newer version is out
      migrate.py         moves work from before 1.0 into the workspace
      vscode.py          prepares the workspace for VS Code
      judge.py           runs one case
      run.py             judges a folder, formats the verdict
      catalog.py         problem lookup
      convert.py         LeetCode's notation to arguments, and answers back to it
      structures.py      ListNode, TreeNode, Node
      checks.py          helpers for a problem's check.py
      reader.py          leet read: a statement laid out for the terminal
      journal.py         journal.jsonl
      progress.py        progress.json: what is solved
      version.py         leet --version
      autorun.py         ▶ support
      colours.py         installs vscode/verdict-colours
      scaffold.py        builds a problem folder from LeetCode: python -m leetkit.scaffold <slug>
      statement.py       LeetCode HTML to Markdown
      index.py           brings the names in problems.json up to date: python -m leetkit.index
      stubs/             the empty solution.py of every problem, used by leet reset
    tests/               kit tests, one file per part of the kit; test_installed.py runs the leet command itself: python3 -m pytest (pytest is their only dependency)

## Releasing

1. Set `version` in `pyproject.toml`, commit, and tag that commit `v<version>`. Push both.
2. In [homebrew-tap](https://github.com/zejj42/homebrew-tap), point `Formula/leet-runner.rb` at the new tag and its
   checksum: `curl -sL https://github.com/zejj42/leet-runner/archive/refs/tags/v<version>.tar.gz | shasum -a 256`.
   From then on, `leet` tells everyone who has an older version.
