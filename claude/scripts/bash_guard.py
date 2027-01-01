"""PreToolUse hook: let Dragon seats run read-only shell commands and nothing else.

Claude Code sends every Bash call in the session here. Calls from the main
session and from other agents pass untouched. A call from a dragon-agents seat
must be made only of commands listed below, written in plain syntax that this
file can read exactly as the shell will.

Exit 0 allows the call to continue to the normal permission checks. Exit 2
blocks it and shows the seat the reason on stderr. The hook never runs any part
of the command. It limits writes; it does not limit what a seat may read.
"""

from __future__ import annotations

import json
import re
import sys

SEAT_PREFIX = "dragon-agents:"
MAX_LENGTH = 10_000


class Blocked(Exception):
    """The command is outside what a read-only seat may run."""


class Word(str):
    """A shell word after quote removal. `plain` means no quotes or escapes."""

    plain: bool

    def __new__(cls, text: str, plain: bool) -> Word:  # noqa: PYI034 (Self needs Python 3.11)
        word = super().__new__(cls, text)
        word.plain = plain
        return word


# Reading the command line ---------------------------------------------------

_REDIRECT = re.compile(r"(?:[012]?>&[12]|(?:[12]|&)?>{1,2} ?/dev/null)(?=[\s;|&]|$)")
_VARIABLE = re.compile(r"\$(?:HOME\b|PWD\b|\{HOME\}|\{PWD\}|\?)")
_UNQUOTED_REFUSED = {
    "`": "command substitution",
    "(": "parentheses; quote them if they are part of an argument",
    ")": "parentheses; quote them if they are part of an argument",
    "{": "braces; quote them if they are part of an argument",
    "}": "braces; quote them if they are part of an argument",
    "<": "input redirection; pass the file as an argument",
}


def split_commands(line: str) -> list[list[Word]]:
    """Split a command line into simple commands, refusing anything unusual."""
    if len(line) > MAX_LENGTH:
        raise Blocked("the command is too long")
    if any(ord(c) < 32 and c not in "\n\t" or ord(c) == 127 for c in line):
        raise Blocked("control characters are not allowed")

    commands: list[list[Word]] = []
    words: list[Word] = []
    text = ""
    in_word = False
    plain = True
    i = 0

    def end_word() -> None:
        nonlocal text, in_word, plain
        if in_word:
            words.append(Word(text, plain))
        text, in_word, plain = "", False, True

    def end_command() -> None:
        nonlocal words
        end_word()
        if words:
            commands.append(words)
        words = []

    def variable(at: int) -> str:
        match = _VARIABLE.match(line, at)
        if match is None:
            raise Blocked(
                "shell variables and substitutions are not allowed, "
                "except $HOME, $PWD, and $?"
            )
        return match[0]

    while i < len(line):
        char = line[i]
        if not in_word or plain:
            match = _REDIRECT.match(line, i)
            # A digit only belongs to the redirect at the start of a word.
            if match and (not in_word or char in ">&"):
                if in_word and char == "&" and line[i : i + 2] != "&>":
                    match = None
                if match:
                    end_word()
                    i = match.end()
                    continue
        if char == "'":
            end = line.find("'", i + 1)
            if end < 0:
                raise Blocked("a quote is not closed")
            text += line[i + 1 : end]
            in_word, plain, i = True, False, end + 1
        elif char == '"':
            in_word, plain = True, False
            i += 1
            while True:
                if i >= len(line):
                    raise Blocked("a quote is not closed")
                char = line[i]
                if char == '"':
                    i += 1
                    break
                if char == "`":
                    raise Blocked("command substitution is not allowed")
                if char == "$" and i + 1 < len(line) and line[i + 1] not in ' "|)/':
                    found = variable(i)
                    text += found
                    i += len(found)
                elif char == "\\" and i + 1 < len(line):
                    following = line[i + 1]
                    if following == "\n":
                        pass
                    elif following in '$`"\\':
                        text += following
                    else:
                        text += char + following
                    i += 2
                else:
                    text += char
                    i += 1
        elif char == "\\":
            if i + 1 >= len(line):
                raise Blocked("the command ends in a backslash")
            if line[i + 1] != "\n":
                text += line[i + 1]
                in_word, plain = True, False
            i += 2
        elif char in " \t":
            end_word()
            i += 1
        elif char in "\n;":
            end_command()
            i += 1
        elif char == "|" or line.startswith("&&", i):
            end_command()
            i += 2 if line[i : i + 2] in ("||", "|&", "&&") else 1
        elif char == "&":
            raise Blocked("background commands are not allowed")
        elif char == ">":
            raise Blocked("writing to a file is not allowed; only /dev/null is")
        elif char in _UNQUOTED_REFUSED:
            raise Blocked(f"unquoted {_UNQUOTED_REFUSED[char]}")
        elif char == "$":
            found = variable(i)
            text += found
            in_word = True
            i += len(found)
        elif char == "#" and not in_word:
            raise Blocked("comments are not allowed; quote the # if it is an argument")
        else:
            # A leading glob can expand to a file whose name looks like an option.
            if char in "*?[" and (not text or text.startswith("-")):
                raise Blocked("a word may not start with an unquoted glob; write ./*")
            text += char
            in_word = True
            i += 1
    end_command()
    return commands


# Checking each command ------------------------------------------------------


def refuse_options(args: list[Word], names: str, letters: str = "") -> None:
    """Refuse long options in `names`, including abbreviations, and short letters.

    Many tools accept `--out` for `--output`, so a prefix counts as a match.
    """
    for arg in args:
        if arg.startswith("--"):
            given = arg[2:].split("=", 1)[0]
            for name in names.split():
                if given and (name.startswith(given) or given == name):
                    raise Blocked(f"the option {arg.split('=', 1)[0]} is not allowed")
        elif arg.startswith("-") and set(arg[1:]) & set(letters):
            raise Blocked(f"the option {arg} is not allowed; write options separately")


def check_any(args: list[Word]) -> None:
    """For tools that have no way to write a file or start a program."""


def check_date(args: list[Word]) -> None:
    if not all(a in ("-u", "-I") or a.startswith("+") for a in args):
        raise Blocked("date may only print the current date")


def check_fd(args: list[Word]) -> None:
    refuse_options(args, "exec exec-batch", "xX")


def check_find(args: list[Word]) -> None:
    for arg in args:
        if re.match(r"-(exec|ok|delete|fprint|fls)", arg):
            raise Blocked(f"find {arg} is not allowed")


def check_rg(args: list[Word]) -> None:
    refuse_options(args, "pre hostname-bin search-zip", "z")


def check_sed(args: list[Word]) -> None:
    ok = (
        len(args) >= 2
        and args[0] == "-n"
        and re.fullmatch(r"(\d+|\$)(,(\d+|\$))?p(;(\d+|\$)(,(\d+|\$))?p)*", args[1])
        and not any(a.startswith("-") for a in args[2:])
    )
    if not ok:
        raise Blocked("sed may only print lines, as in: sed -n '10,20p' FILE")


def check_sort(args: list[Word]) -> None:
    refuse_options(args, "output compress-program temporary-directory", "oT")


def check_uniq(args: list[Word]) -> None:
    if not all(re.fullmatch(r"-[cdui]+", a) for a in args):
        raise Blocked("uniq may only filter a pipe, with -c, -d, -u, or -i")


_GIT_READS = frozenset(
    [
        "blame",
        "cat-file",
        "describe",
        "diff",
        "diff-tree",
        "for-each-ref",
        "grep",
        "log",
        "ls-files",
        "ls-remote",
        "ls-tree",
        "merge-base",
        "name-rev",
        "rev-list",
        "rev-parse",
        "shortlog",
        "show",
        "show-ref",
        "status",
    ]
)
_GIT_REFUSED = "output ext-diff textconv filters open-files-in-pager upload-pack exec"


def check_git(args: list[Word]) -> None:
    rest = list(args)
    while rest and rest[0].startswith("-"):
        if rest[0] == "-C" and len(rest) > 1:
            del rest[:2]
        elif rest[0] in ("--no-pager", "--no-optional-locks", "--version"):
            del rest[0]
        else:
            raise Blocked(f"git {rest[0]} is not allowed; use git -C DIR COMMAND")
    if not rest:
        return
    command, rest = rest[0], rest[1:]
    if command in ("tag", "branch"):
        _check_git_listing(command, rest)
    elif command == "remote":
        if rest and rest != ["-v"] and rest[0] != "get-url":
            raise Blocked("git remote may only list remotes")
    elif command in ("worktree", "stash"):
        if rest[:1] != ["list"]:
            raise Blocked(f"git {command} may only be used with list")
        # `git stash list` hands its options to `git log`, which can write files.
        refuse_options(rest[1:], _GIT_REFUSED)
    elif command in _GIT_READS:
        refuse_options(rest, _GIT_REFUSED, "O" if command == "grep" else "")
        if command == "ls-remote" and any("::" in a for a in rest):
            raise Blocked("git ls-remote may not use a helper transport")
    else:
        raise Blocked(f"git {command} is not a listed read command")


# Accepted, not refused: a later option can cancel the list form and create or
# delete refs, and git adds new ones (2.98.0 added --delete-merged).
_GIT_LISTING_OPTIONS = frozenset(
    [
        "-l",
        "--list",
        "-i",
        "--ignore-case",
        "--sort",
        "--format",
        "--color",
        "--no-color",
        "--column",
        "--no-column",
        "--omit-empty",
        "--contains",
        "--no-contains",
        "--merged",
        "--no-merged",
        "--points-at",
    ]
)
_GIT_BRANCH_OPTIONS = frozenset(
    [
        "-a",
        "--all",
        "-r",
        "--remotes",
        "-v",
        "-vv",
        "--verbose",
        "--abbrev",
        "--no-abbrev",
        "--show-current",
    ]
)


def _check_git_listing(command: str, args: list[Word]) -> None:
    """`git tag NAME` and `git branch NAME` create refs, so require a list form."""
    if command == "branch" and set(args) <= {
        "-a", "-r", "-v", "-vv", "--all", "--remotes", "--show-current"
    }:  # fmt: skip
        return
    if args and args[0] not in ("-l", "--list"):
        raise Blocked(f"start with the list flag, as in: git {command} --list ...")
    allowed = _GIT_LISTING_OPTIONS
    if command == "branch":
        allowed |= _GIT_BRANCH_OPTIONS
    for arg in args[1:]:
        if not arg.startswith("-") or arg.split("=", 1)[0] in allowed:
            continue
        if command == "tag" and re.fullmatch(r"-n\d*", arg):
            continue
        raise Blocked(f"git {command} {arg} is not a listing option")


_GH_READS = {
    "issue": "list view status",
    "pr": "list view checks diff status",
    "run": "list view",
    "workflow": "list view",
    "release": "list view",
    "label": "list",
    "repo": "view list",
    "ruleset": "list view check",
    "search": "code commits issues prs repos",
}


def check_gh(args: list[Word]) -> None:
    if args[:1] == ["api"]:
        _check_gh_api(args[1:])
        return
    group = args[0] if args else ""
    if group not in _GH_READS or len(args) < 2:
        raise Blocked("use a gh read command, as in: gh issue list -R OWNER/REPO")
    if args[1] not in _GH_READS[group].split():
        raise Blocked(f"gh {group} {args[1]} is not a listed read command")
    # -w opens a browser everywhere except `gh run list`, where it names a workflow.
    letters = "" if args[:2] == ["run", "list"] else "w"
    refuse_options(args[2:], "web", letters)


def _check_gh_api(args: list[Word]) -> None:
    """Allow GET requests to GitHub's REST API and nothing that changes them."""
    endpoint = None
    i = 0
    while i < len(args):
        arg = args[i]
        value = args[i + 1] if i + 1 < len(args) else ""
        if arg in ("-X", "--method"):
            if value != "GET":
                raise Blocked("gh api may only send GET requests")
            i += 2
        elif arg in ("-H", "--header"):
            if not re.fullmatch(
                r"(?i)(accept|x-github-api-version): *[\w./+;=, -]+", value
            ):
                raise Blocked("gh api may only set Accept or API version headers")
            i += 2
        elif arg in ("-q", "--jq", "-t", "--template"):
            i += 2
        elif arg in (
            "--paginate",
            "--slurp",
            "-i",
            "--include",
            "--method=GET",
        ) or arg.startswith("--jq="):
            i += 1
        elif arg.startswith("-"):
            raise Blocked(f"gh api {arg} is not allowed; put parameters in the URL")
        elif endpoint is None:
            endpoint = arg
            i += 1
        else:
            raise Blocked("gh api takes one endpoint")
    if endpoint is None:
        raise Blocked("gh api needs an endpoint")
    if "://" in endpoint or endpoint.lstrip("/").startswith("graphql"):
        raise Blocked("gh api may only use REST paths, such as repos/OWNER/REPO/tags")


COMMANDS = {
    **dict.fromkeys(
        [
            "basename",
            "cat",
            "cksum",
            "cmp",
            "comm",
            "cut",
            "diff",
            "dirname",
            "echo",
            "grep",
            "head",
            "jq",
            "ls",
            "nl",
            "od",
            "pwd",
            "readlink",
            "realpath",
            "sha256sum",
            "stat",
            "tail",
            "tr",
            "true",
            "wc",
            "which",
        ],
        check_any,
    ),
    "date": check_date,
    "fd": check_fd,
    "find": check_find,
    "gh": check_gh,
    "git": check_git,
    "rg": check_rg,
    "sed": check_sed,
    "sort": check_sort,
    "uniq": check_uniq,
}


def check(line: str) -> None:
    """Raise Blocked unless every command in the line is a permitted read."""
    for words in split_commands(line):
        name, args = words[0], words[1:]
        if not name.plain or name not in COMMANDS:
            raise Blocked(f"{str(name)[:60]!r} is not on the read-only command list")
        COMMANDS[name](args)


def main() -> int:
    call = json.load(sys.stdin)
    if not str(call.get("agent_type") or "").startswith(SEAT_PREFIX):
        return 0
    try:
        check(call["tool_input"]["command"])
    except Blocked as reason:
        print(
            f"Blocked: Dragon seats are read-only. Reason: {reason}. "
            f"Allowed commands: {' '.join(sorted(COMMANDS))}. "
            "Run one plain command at a time, or report the evidence as unavailable.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
