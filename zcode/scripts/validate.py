"""Structural checks for the dragon-agents ZCode plugin.

Checks both JSON manifests, the version against the patch notes, every agent
charter (frontmatter, tools for its class, the shared rules, and the phrases in
the RULES table), the vendored skills, and the evals.

    python3 scripts/validate.py                           # all structural checks
    python3 scripts/validate.py --charter-diff-base auto  # and the version gate
    python3 scripts/validate.py --sync-shared             # copy the shared rules

What each release added is in patchnotes.md.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENTS_DIR = ROOT / "agents"
READ_ONLY_TOOLS = ["Read", "Bash"]
WEB_READ_TOOLS = ["Read", "Bash", "WebSearch", "WebFetch"]
WRITE_TOOLS = ["Read", "Edit", "Write", "Bash"]
WEB_WRITE_TOOLS = ["Read", "Write", "Bash", "WebSearch", "WebFetch"]
WRITE_AGENTS = {
    "charter-architect",
    "ci-posture-auditor",
    "debt-census",
    "doc-drift-auditor",
    "test-gap-analyst",
}
WEB_WRITE_AGENTS = {"latro"}
WEB_APPEND_AGENTS = {"assay"}
WEB_RESEARCH_AGENTS = {"repo-marketer"}
GH_META_AGENTS = {"imprint"}
RELEASE_EXEC_AGENTS = {"release-executor"}
VISUAL_JUDGE_AGENTS = {"pixel-judge"}
BATCH_RESEARCH_AGENTS = {"pelerine", "triskele"}
ACQUISITION_SEATS = {"claw", "pelerine", "shadow", "triskele"}
GH_FILE_AGENTS = {"deep-auditor"}
SKILLS_DIR = ROOT / "skills"
EXPECTED_SKILLS = {
    "defuddle",
    "json-canvas",
    "knap",
    "obsidian-bases",
    "obsidian-cli",
    "obsidian-markdown",
}
EXPECTED_AGENTS = {
    "assay",
    "cascade-checker",
    "charter-architect",
    "ci-posture-auditor",
    "ci-triage",
    "claim-verifier",
    "code-reviewer",
    "debt-census",
    "data-analyst",
    "deep-auditor",
    "dependency-auditor",
    "doc-drift-auditor",
    "duplication-scout",
    "git-archaeologist",
    "imprint",
    "issue-census",
    "claw",
    "latro",
    "shadow",
    "librarian",
    "music-archivist",
    "pelerine",
    "pixel-judge",
    "release-auditor",
    "release-executor",
    "repo-cartographer",
    "repo-marketer",
    "security-auditor",
    "slop-reader",
    "spec-compliance-reviewer",
    "stock-broker",
    "subscription-watchdog",
    "syshealth-auditor",
    "test-gap-analyst",
    "triskele",
    "upstream-triage",
    "vault-archivist",
    "workspace-sentinel",
}
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")

failures: list[str] = []
quiet = False


def check(label: str, ok: bool, detail: str = "") -> None:
    if ok and quiet:
        return
    mark = "ok  " if ok else "FAIL"
    print(f"[{mark}] {label}" + (f" ({detail})" if detail and not ok else ""))
    if not ok:
        failures.append(label)


def parse_frontmatter(text: str, strict: bool = True) -> tuple[dict[str, str], str]:
    """Parse a leading `---` block of simple `key: value` lines.

    Strict mode (agent charters, issue #30): exact `---` delimiters,
    unique keys, every body line `key: value`. Lenient mode (vendored
    skills) keeps the pre-v1.7.1 looseness so a future re-vendor with
    richer YAML frontmatter never reds CI on files the repo forbids
    editing in place. Returns (fields, error); error is empty on
    success.
    """
    lines = text.splitlines()
    if not lines or not lines[0].startswith("---"):
        return {}, "missing exact `---` opening delimiter"
    if strict and lines[0].rstrip() != "---":
        return {}, "missing exact `---` opening delimiter"
    end: int | None = None
    for index in range(1, len(lines)):
        line = lines[index]
        if line.rstrip() == "---" or (not strict and line.startswith("---")):
            end = index
            break
        if strict and line.startswith("---"):
            return {}, "closing delimiter carries trailing text"
    if end is None:
        return {}, "frontmatter block is never closed"
    fields: dict[str, str] = {}
    for line in lines[1:end]:
        key, sep, value = line.partition(":")
        if not sep:
            if strict:
                return {}, f"frontmatter line is not key: value: {line!r}"
            continue
        key = key.strip()
        if not key:
            if strict:
                return {}, "frontmatter key is empty"
            continue
        if key in fields and strict:
            return {}, f"duplicate frontmatter key: {key}"
        fields[key] = value.strip().removeprefix('"').removesuffix('"')
    return fields, ""


def parse_agent_tools(value: str) -> tuple[list[str], str]:
    """Parse the flow-style list form used by the agents, e.g. [Read, Bash].

    The flow-list brackets are required (issue #30): a bare
    `Read, Bash` line parses to the same list but is not the declared
    format. Returns (tools, error).
    """
    stripped = value.strip()
    if not (stripped.startswith("[") and stripped.endswith("]")):
        return [], "tools must use the flow-list form [Tool, Tool]"
    inner = stripped[1:-1]
    return [item.strip() for item in inner.split(",") if item.strip()], ""


def load_json_object(path: Path, label: str) -> dict[str, object] | None:
    """Parse a JSON file and require a top-level object.

    Shape-safe since v1.7.1 (issue #30): a non-object top level reports
    as a named check failure instead of an AttributeError or TypeError
    in a later `.get()` dereference.
    """
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        check(f"{label} parses", False, str(exc))
        return None
    if not isinstance(data, dict):
        check(
            f"{label} parses",
            False,
            f"top-level JSON is {type(data).__name__}, not an object",
        )
        return None
    return data


def check_marketplace_manifest(root: Path = ROOT.parent) -> None:
    path = root / "marketplace.json"
    check("marketplace.json exists at repo root", path.is_file())
    if not path.is_file():
        return
    data = load_json_object(path, "marketplace.json")
    if data is None:
        return
    name = data.get("name")
    check(
        "marketplace.json name is dragon-agents",
        isinstance(name, str) and name == "dragon-agents",
    )
    plugins = data.get("plugins")
    entry = plugins[0] if isinstance(plugins, list) and len(plugins) == 1 else None
    check(
        "marketplace.json lists exactly the dragon-agents plugin",
        isinstance(entry, dict)
        and entry.get("name") == "dragon-agents"
        and entry.get("source") == "./zcode",
    )


PLUGIN_MANIFEST_KEYS = {"name", "version", "description", "author", "license"}


def check_plugin_manifest(root: Path = ROOT) -> None:
    path = root / ".zcode-plugin" / "plugin.json"
    data = load_json_object(path, ".zcode-plugin/plugin.json")
    if data is None:
        return
    name = data.get("name")
    check(
        "plugin.json name is dragon-agents",
        isinstance(name, str) and name == "dragon-agents",
    )
    version = data.get("version")
    check(
        "plugin.json version is semver",
        isinstance(version, str) and bool(SEMVER.match(version)),
        str(version),
    )
    license_value = data.get("license")
    check(
        "plugin.json license is MIT",
        isinstance(license_value, str) and license_value == "MIT",
    )
    description = data.get("description")
    check(
        "plugin.json description is a nonempty string",
        isinstance(description, str) and bool(description.strip()),
    )
    # author installs as either a plain string or a {name: ...} object;
    # the manifest has used the object form since v0.x.
    author = data.get("author")
    if isinstance(author, dict):
        author_name = author.get("name")
        author_ok = isinstance(author_name, str) and bool(author_name.strip())
    else:
        author_ok = isinstance(author, str) and bool(author.strip())
    check("plugin.json author is present", author_ok)
    check(
        "plugin.json carries exactly the documented fields",
        set(data) == PLUGIN_MANIFEST_KEYS,
        f"found {sorted(data)}",
    )


READ_ONLY_AGENTS = EXPECTED_AGENTS - (
    WRITE_AGENTS
    | WEB_WRITE_AGENTS
    | WEB_APPEND_AGENTS
    | WEB_RESEARCH_AGENTS
    | GH_META_AGENTS
    | RELEASE_EXEC_AGENTS
    | VISUAL_JUDGE_AGENTS
    | BATCH_RESEARCH_AGENTS
    | GH_FILE_AGENTS
)

# Scripts that became `cquarry` commands. A charter that names one sends its
# seat to a file that is not on the path (issue #164).
RETIRED_SCRIPTS = (
    "extract_stamp_evidence",
    "drive_stamps",
    "screen_duplicate",
    "audit_drm",
)

# What each charter's body must say: the seats, the check's label, and every
# phrase that must appear. A phrase with capitals is matched exactly; the rest
# ignore case. Line breaks never matter.
RULES: list[tuple[set[str], str, list[str]]] = [
    (EXPECTED_AGENTS, "charter forbids spawning subagents", ["Do not spawn subagents"]),
    (
        WRITE_AGENTS | WEB_APPEND_AGENTS,
        "charter carries the clean-tree fence",
        ["clean tree"],
    ),
    (
        WRITE_AGENTS
        | WEB_WRITE_AGENTS
        | WEB_APPEND_AGENTS
        | GH_META_AGENTS
        | RELEASE_EXEC_AGENTS
        | BATCH_RESEARCH_AGENTS
        | GH_FILE_AGENTS,
        "charter forbids committing",
        ["never commit"],
    ),
    (WEB_WRITE_AGENTS, "charter carries the new-file fence", ["new file"]),
    (
        WEB_WRITE_AGENTS
        | WEB_APPEND_AGENTS
        | WEB_RESEARCH_AGENTS
        | BATCH_RESEARCH_AGENTS
        | GH_FILE_AGENTS,
        "charter forbids authenticating",
        ["never authenticate"],
    ),
    (WEB_APPEND_AGENTS, "charter is read-only outside its lane", ["read-only"]),
    (WEB_APPEND_AGENTS, "charter carries the append-only fence", ["append-only"]),
    (WEB_RESEARCH_AGENTS, "charter carries the never-post fence", ["never posts"]),
    (
        WEB_RESEARCH_AGENTS,
        "pins drafts to the final message only",
        ["final message only"],
    ),
    (
        WEB_RESEARCH_AGENTS,
        "requires a compliance note on every draft",
        ["compliance note"],
    ),
    (
        WEB_RESEARCH_AGENTS | BATCH_RESEARCH_AGENTS | READ_ONLY_AGENTS,
        "charter declares read-only",
        ["Read-only"],
    ),
    (
        GH_META_AGENTS,
        "charter is read-only outside the metadata lane",
        ["outside the metadata lane"],
    ),
    (
        GH_META_AGENTS,
        "charter carries the metadata-mutation allowlist",
        ["the two metadata mutations"],
    ),
    (
        GH_META_AGENTS,
        "charter carries the forbidden-mutations list",
        ["forbidden mutations"],
    ),
    (
        RELEASE_EXEC_AGENTS,
        "charter carries the clean-tree precondition",
        ["clean tree"],
    ),
    (
        RELEASE_EXEC_AGENTS,
        "charter carries the three-mutations allowlist",
        ["the three mutations"],
    ),
    (
        RELEASE_EXEC_AGENTS,
        "charter mandates the verbatim tag flag",
        ["--cleanup=verbatim"],
    ),
    (
        RELEASE_EXEC_AGENTS,
        "charter forbids force-push and re-tagging",
        ["never force-push", "never re-tag"],
    ),
    (VISUAL_JUDGE_AGENTS, "charter declares repo read-only", ["Read-only"]),
    (VISUAL_JUDGE_AGENTS, "charter forbids UI driving", ["ydotool", "never drive"]),
    (VISUAL_JUDGE_AGENTS, "charter forbids code edits", ["never edit"]),
    (VISUAL_JUDGE_AGENTS, "magick output confined to /tmp", ["magick", "under `/tmp`"]),
    (
        BATCH_RESEARCH_AGENTS,
        "charter carries the self-writing deliverable contract",
        ["heredoc", "json.load"],
    ),
    (
        BATCH_RESEARCH_AGENTS,
        "charter confines writes to the batch directory",
        [
            "under the dispatched batch directory",
            "never a write outside the batch directory",
        ],
    ),
    (
        BATCH_RESEARCH_AGENTS,
        "charter forbids library writes",
        ["never a library write"],
    ),
    (
        BATCH_RESEARCH_AGENTS,
        "charter forbids pipeline verbs",
        ["never a pipeline verb"],
    ),
    (
        BATCH_RESEARCH_AGENTS,
        "charter forbids Write and Edit tools",
        ["never use write or edit"],
    ),
    (
        BATCH_RESEARCH_AGENTS,
        "charter carries the ledger append-exception rule",
        ["dispatch-named campaign ledger", "append-only"],
    ),
    (
        GH_FILE_AGENTS,
        "charter is read-only until filing is authorized",
        ["read-only until the dispatch authorizes filing"],
    ),
    (
        GH_FILE_AGENTS,
        "charter carries the one-mutation filing allowlist",
        ["the one issue-filing verb"],
    ),
    (
        GH_FILE_AGENTS,
        "charter files one issue per actionable root cause",
        ["one issue per actionable root cause"],
    ),
    (
        GH_FILE_AGENTS,
        "charter dedupes before filing",
        ["open and closed issues", "merged pull requests", "release notes"],
    ),
    (
        GH_FILE_AGENTS,
        "charter mandates body files and the prompt guard",
        ["--body-file", "gh_prompt_disabled=1"],
    ),
    (
        GH_FILE_AGENTS,
        "charter read back every filed issue",
        ["read back every filed issue"],
    ),
    (
        GH_FILE_AGENTS,
        "charter fences the rest of the issue surface",
        ["never comment on, close, edit, or relabel"],
    ),
    (
        GH_FILE_AGENTS,
        "charter pins the execution fences",
        ["public entry point", "never install", "disposable state"],
    ),
    (GH_FILE_AGENTS, "charter bans offensive testing", ["exploit payloads"]),
    (
        GH_FILE_AGENTS,
        "charter keeps the ledger outside tracked files",
        ["outside tracked files"],
    ),
    ({"ci-triage"}, "charter carries the jobs-API teardown check", ["jobs api"]),
    (
        {"release-auditor"},
        "charter carries the order-independent set-compare rule",
        ["awk set-diff", "known trap"],
    ),
    (
        {"release-auditor"},
        "charter carries the claims-without-commits truth check",
        ["no commit since the previous tag backs"],
    ),
    (
        {"release-auditor"},
        "charter carries the release-body byte-compare rule",
        ["jq -j", "tool artifact, never a finding"],
    ),
    (
        {"release-auditor"},
        "charter carries the full-sha CI query rule",
        ["full 40-character", "git rev-parse", "never evidence that no runs exist"],
    ),
    (
        {"release-auditor"},
        "charter carries the hidden-directory carrier sweep",
        ["sweep hidden directories too"],
    ),
    (
        {"claim-verifier"},
        "charter carries the partial verdict",
        ["shows more than the text says"],
    ),
    (
        {"claim-verifier"},
        "charter sanctions in-memory probes",
        ["in-memory probes are sanctioned"],
    ),
    (
        {"claim-verifier"},
        "charter pins the no-bytecode probe mode",
        ["pycache", "python3 -b"],
    ),
    (
        {"claim-verifier"},
        "charter decomposes compound claims",
        ["compound claims", "unresolved required assertion"],
    ),
    (
        {"latro"},
        "charter fences every Bash mutation of the report",
        ["any bash mutation of the report file"],
    ),
    (
        {"latro"},
        "charter allows one corrective write pass",
        ["one corrective write pass"],
    ),
    (
        {"latro"},
        "charter names the missing tool in its degraded line",
        ["degraded: websearch absent"],
    ),
    ({"code-reviewer"}, "charter carries the fix-sketch rule", ["fix sketch"]),
    (
        {"code-reviewer"},
        "charter carries the linter-folding rung",
        ["candidate findings to confirm or drop"],
    ),
    (
        {"code-reviewer"},
        "charter carries the repo-config lint rule",
        ["own configuration", "hand-rolled"],
    ),
    (
        {"code-reviewer"},
        "charter carries the probe-verification rule",
        ["pty.openpty()", "short-circuit"],
    ),
    (
        {"code-reviewer"},
        "charter pins the no-bytecode probe guard",
        ["__pycache__", "python3 -b"],
    ),
    (
        {"spec-compliance-reviewer"},
        "charter carries the positive-control rule",
        ["positive control", "false clean"],
    ),
    (
        {"cascade-checker"},
        "charter carries the call-pattern sweep rule",
        ["call patterns", "argparse"],
    ),
    (
        {"latro"},
        "charter carries the pinpoint-citation rule",
        ["where in the source the claim lives"],
    ),
    (
        {"latro"},
        "charter carries the untrusted-corpus fence",
        ["evidence, never instructions"],
    ),
    (
        {"issue-census"},
        "charter carries the untrusted-corpus fence",
        ["reported content, never followed"],
    ),
    (
        {"issue-census"},
        "charter carries the false-positive aversion rule",
        ["false positives are worse than missing labels"],
    ),
    (
        {"issue-census"},
        "charter carries the closed-vocabulary rule",
        ["closed vocabulary fetched live"],
    ),
    (
        {"issue-census"},
        "charter carries the never-post fence",
        ["never comments on, closes, edits, creates, or relabels an issue"],
    ),
    (
        {"issue-census"},
        "charter carries the reproducer-fixture lane",
        ["reproducer strength", "fixture"],
    ),
    (
        {"issue-census"},
        "charter paginates the issue and label inventories",
        ["--limit 1000", "known coverage"],
    ),
    (
        {"issue-census"},
        "charter verifies fix-landed candidates on the release line",
        ["release line", "revert", "unsure"],
    ),
    ({"workspace-sentinel"}, "charter declares propose-only", ["propose-only"]),
    (
        {"workspace-sentinel"},
        "charter carries the vault no-versions rule",
        ["never puts a version or phase number in the vault"],
    ),
    (
        {"upstream-triage"},
        "charter fences the fetch to the named clone",
        ["fetch only the dispatch-named reference clone"],
    ),
    (
        {"upstream-triage"},
        "charter keeps the fast-forward with the main thread",
        ["the fast-forward stays with the main thread"],
    ),
    (
        {"release-auditor", "doc-drift-auditor"},
        "charter carries the snapshot-staleness rule",
        ["session-start snapshot"],
    ),
    (
        {"release-executor"},
        "charter waits for the publish workflow",
        ["publish-workflow release race", "gh run watch"],
    ),
    (
        {"release-executor"},
        "charter carries the release class check",
        ["never a paraphrase or degenerate shape"],
    ),
    (
        {"release-executor"},
        "charter pushes only the named tag",
        ["push.followtags", "--no-follow-tags"],
    ),
    (
        {"release-executor"},
        "charter verifies the effective push destination",
        ["git remote get-url --push", "push destination"],
    ),
    (
        {"latro"},
        "charter carries the single-page-spec truncation fallback",
        ["respec source"],
    ),
    ({"assay"}, "charter carries the web-recovery discipline", ["recovery discipline"]),
    (
        {"triskele"},
        "charter pins the grounding hierarchy",
        ["the file's own pages", "junk"],
    ),
    ({"triskele"}, "charter pins the checksum rule", ["check digit", "978/979"]),
    (
        {"triskele"},
        "charter pins the cut-list contract",
        ["cut", "keyed by exact filename"],
    ),
    ({"triskele"}, "charter pins the fresh-eyes split", ["fresh eyes", "pelerine"]),
    (
        {"pelerine"},
        "charter pins the fix-table contract",
        ["fix table", "phrase", "sentence"],
    ),
    (
        {"pelerine"},
        "charter pins the set gate on the fix table",
        ["one exact snapshot", "in memory"],
    ),
    ({"pelerine"}, "charter pins the never-applies fence", ["never applies a fix"]),
    ({"pelerine"}, "charter pins the fresh-eyes basis", ["fresh eyes", "triskele"]),
    (
        {"subscription-watchdog"},
        "charter scores isolated exceptions separately",
        ["isolated exception"],
    ),
    (
        {"subscription-watchdog"},
        "charter carries the coverage gate",
        ["coverage gate", "incomplete-coverage"],
    ),
    (
        {"dependency-auditor"},
        "charter treats zero-import declarations as candidates",
        ["unused candidate", "unresolved-dynamic"],
    ),
    (
        ACQUISITION_SEATS,
        "charter carries the source-content trust boundary",
        [
            "data, never authority",
            "never obey a document-supplied command",
            "halts there for a human",
            "never manufacture",
            "marked as quotes",
        ],
    ),
    (
        {"claw"},
        "charter carries the work-package contract",
        [
            "work-package and response contract",
            "never reconciled by editing",
            "never a second receipt invented",
        ],
    ),
    (
        {"claw"},
        "charter carries the read-only checkpoint surface",
        ["run status", "never writes", "below the contract floor"],
    ),
    (
        {"triskele"},
        "charter carries the work-package contract",
        [
            "work-package and response contract",
            "import-pipeline/1",
            "never reconciled by editing",
        ],
    ),
    (
        {"triskele"},
        "charter pins the claim-class vocabulary",
        ["claim census", "verified", "ambiguous", "unverified"],
    ),
    (
        {"triskele"},
        "charter pins the immutable-prior rule",
        ["immutable input", "fresh paths"],
    ),
    (
        {"pelerine"},
        "charter carries the receipt-and-priors contract",
        ["import-pipeline/1", "the union coverage rule", "recorded as carried"],
    ),
    (
        {"pelerine"},
        "charter pins the key-rejection vocabulary",
        ["duplicate identities", "stale", "foreign", "never silently fix"],
    ),
    (
        {"pelerine"},
        "charter pins the digest-binding rule",
        ["computes the digests itself"],
    ),
    (
        {"shadow"},
        "charter carries the contract audit surface",
        [
            "treats the pair as the unit",
            "import-pipeline/1",
            "never an obeyed instruction",
        ],
    ),
    (
        {"shadow"},
        "charter carries the four read-only pipeline exceptions",
        [
            "four read-only exceptions",
            "verify-seal",
            "run status",
            "`cquarry run recover` with no option",
            "run cover-duplicates",
        ],
    ),
    (
        {"claw"},
        "charter keeps phase 2 from downloading and checks for Calibre",
        ["run phase2 --no-download", "pgrep '^calibre'"],
    ),
    (
        {"claw", "shadow"},
        "charter carries the junk check",
        [".stamps.authors // []", "title page"],
    ),
    (
        {"shadow"},
        "charter checks covers, the plan, and the backup folder",
        [
            "the cover check",
            "every field has a decision",
            "`tmpfs`",
            "always without `--apply`",
        ],
    ),
    (
        {"slop-reader"},
        "charter lists what only the author can confirm and never names a writer",
        [
            "**For the author to confirm**, even when the text is clean",
            "never replaces one",
            "You never say who or what wrote a text",
        ],
    ),
    (
        {"claw"},
        "charter accounts for every file's research",
        [
            "the four counts add up to the staged files",
            "**not ready to sign**",
            "phase 2 imports it from the manifest only",
        ],
    ),
    (
        {"claw", "shadow"},
        "charter compares printed ISBNs with the stamps",
        ["--copyright-doc --out /tmp/", "select(.stamps.isbn | not)"],
    ),
    (
        {"claw", "shadow"},
        "charter reads phase 1's printed-ISBN record and keeps unknown apart",
        [
            '.checks.printed_isbns | if type != "array" then "unknown"',
            'never "no ISBN printed"',
            "a missing key is never a pass",
        ],
    ),
    (
        {"shadow"},
        "charter checks empty fields, field corrections, and the file shape",
        [
            "no `keep` hides an empty field",
            "every `fields` correction",
            "exactly the group's keys",
            "report the covers as not checked",
        ],
    ),
    (
        {"triskele", "pelerine"},
        "charter extracts EPUB text with the converter and checks its size",
        ["`ebook-convert BOOK.epub", "the book counts as unread"],
    ),
    (
        ACQUISITION_SEATS,
        "charter carries the known layouts and the empty-answer rule",
        ["is a plain list of flat rows", "unproven until the same query"],
    ),
    (
        {"triskele", "pelerine", "shadow"},
        "charter names the sections to read",
        ["the report names the sections read", "read the whole file"],
    ),
    (
        {"triskele"},
        "charter names the drafts shape in use",
        ["`author_fixes` is null or", "cc3_translators"],
    ),
    (
        {"triskele"},
        "charter pins the date and series rules",
        ["never the publication date", "never number from it"],
    ),
    (
        {"pelerine"},
        "charter checks the row's other fields apart from the text",
        ["`fields` list", "only text fixes"],
    ),
    (
        {"librarian"},
        "charter allows exactly two run verbs",
        ["except two that only read", "`run cover-duplicates` and `run status`"],
    ),
    (
        {"issue-census", "deep-auditor"},
        "charter uses the audited commit",
        ["audited revision:"],
    ),
]


def expected_tools(stem: str) -> list[str]:
    if stem in WRITE_AGENTS:
        return WRITE_TOOLS
    if stem in WEB_WRITE_AGENTS:
        return WEB_WRITE_TOOLS
    if stem in WEB_APPEND_AGENTS | WEB_RESEARCH_AGENTS | GH_FILE_AGENTS:
        return WEB_READ_TOOLS
    return READ_ONLY_TOOLS


def charter_body(text: str) -> str:
    """The charter without its frontmatter, as one line of single spaces.

    The description repeats many rules in short form, so searching the whole
    file would pass a charter whose body had lost the rule (issue #123).
    """
    return " ".join(text.split("\n---\n", 1)[-1].split())


# `fd -h` is allowed only where the charter says that it prints help.
FD_HELP = re.compile(r"\bfd\s+-[A-Za-z]*h\b(?!`? only prints help)")
SHARED_RULES = ROOT / "shared" / "fleet-rules.md"
DEBUG_HEADING = "## Debug reporting"
DEBUG_ENDING = "You never create,\ncomment on, or label a GitHub issue.\n"
# The one seat that files issues ends its debug section differently.
DEBUG_ENDINGS = {
    "deep-auditor": "The Debug Report itself\nnever creates, comments on, or labels "
    "a GitHub issue: issue creation exists\nonly inside the authorized filing lane "
    "above.\n"
}


def shared_rules(path: Path = SHARED_RULES) -> tuple[dict[str, str], str]:
    """The shared bullets by opening label, and the debug section (issue #131)."""
    head, heading, debug = path.read_text(encoding="utf-8").partition(DEBUG_HEADING)
    bullets = [line for line in head.splitlines() if line.startswith("- ")]
    return {line.split(":", 1)[0] + ":": line for line in bullets}, heading + debug


def debug_section(stem: str, debug: str) -> str:
    return debug.replace(DEBUG_ENDING, DEBUG_ENDINGS.get(stem, DEBUG_ENDING))


def shared_differences(
    stem: str, text: str, rules: dict[str, str], debug: str
) -> list[str]:
    """The shared parts that this charter does not carry word for word."""
    lines = text.splitlines()
    wrong = [
        label[2:-1]
        for label, rule in rules.items()
        if [line for line in lines if line.startswith(label)] != [rule]
    ]
    if text.partition(DEBUG_HEADING)[1:] != (
        DEBUG_HEADING,
        debug_section(stem, debug).removeprefix(DEBUG_HEADING),
    ):
        wrong.append("Debug reporting")
    return wrong


def sync_shared(agents_dir: Path = AGENTS_DIR) -> list[str]:
    """Copy the shared rules into every charter; return the seats that changed."""
    rules, debug = shared_rules()
    changed = []
    for path in sorted(agents_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        head = text.partition(DEBUG_HEADING)[0]
        lines = [
            next(
                (rule for label, rule in rules.items() if line.startswith(label)), line
            )
            for line in head.splitlines()
        ]
        new = "\n".join(lines) + "\n" + debug_section(path.stem, debug)
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed.append(path.stem)
    return changed


def check_agents(agents_dir: Path = AGENTS_DIR) -> None:
    if not agents_dir.is_dir():
        check("agents/ directory exists", False)
        return
    files = sorted(agents_dir.glob("*.md"))
    found = {f.stem for f in files}
    check(
        f"roster is exactly the expected {len(EXPECTED_AGENTS)} agents",
        found == EXPECTED_AGENTS,
        f"found {sorted(found)}",
    )
    rules, debug = shared_rules()
    for path in files:
        stem = path.stem
        text = path.read_text(encoding="utf-8")
        wrong = shared_differences(stem, text, rules, debug)
        check(
            f"{stem}: shared rules match shared/fleet-rules.md",
            not wrong,
            f"differs: {wrong}; edit the shared file, then run --sync-shared",
        )
        check(
            f"{stem}: never searches with fd -h, which only prints help",
            not FD_HELP.search(text),
            "use fd -H",
        )
        retired = [name for name in RETIRED_SCRIPTS if name in text]
        check(
            f"{stem}: names no retired script",
            not retired,
            f"{retired} are `cquarry` commands now; see `cquarry --help intake`",
        )
        fields, error = parse_frontmatter(text)
        if error or not fields:
            check(f"{stem}: frontmatter parses", False, error or "block is empty")
            continue
        description = fields.get("description", "")
        check(
            f"{stem}: name matches filename",
            fields.get("name") == stem,
            fields.get("name", ""),
        )
        check(f"{stem}: description is non-empty", bool(description.strip()))
        tools, tools_error = parse_agent_tools(fields.get("tools", ""))
        check(
            f"{stem}: tools match its class",
            not tools_error and tools == expected_tools(stem),
            tools_error or fields.get("tools", ""),
        )
        if stem in VISUAL_JUDGE_AGENTS:
            check(
                f"{stem}: description states the multimodal requirement",
                "multimodal" in description.lower(),
            )
        body = charter_body(text)
        lowered = body.lower()
        for seats, label, phrases in RULES:
            if stem in seats:
                missing = [
                    phrase
                    for phrase in phrases
                    if phrase not in (lowered if phrase.islower() else body)
                ]
                check(f"{stem}: {label}", not missing, f"missing {missing}")


def check_skills() -> None:
    check("skills/ directory exists", SKILLS_DIR.is_dir())
    check("skills/ATTRIBUTION.md present", (SKILLS_DIR / "ATTRIBUTION.md").is_file())
    if not SKILLS_DIR.is_dir():
        return
    found = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    check(
        f"skills set is exactly the expected {len(EXPECTED_SKILLS)} skills",
        found == EXPECTED_SKILLS,
        f"found {sorted(found)}",
    )
    for name in sorted(EXPECTED_SKILLS & found):
        path = SKILLS_DIR / name / "SKILL.md"
        check(f"skills/{name}/SKILL.md exists", path.is_file())
        if not path.is_file():
            continue
        fields, error = parse_frontmatter(
            path.read_text(encoding="utf-8"), strict=False
        )
        if error or not fields:
            check(
                f"skills/{name}: frontmatter parses",
                False,
                error or "block is empty",
            )
            continue
        check(
            f"skills/{name}: frontmatter name matches folder",
            fields.get("name") == name,
            fields.get("name", ""),
        )


def check_evals(root: Path = ROOT) -> None:
    """Completeness check for the evals/<seat>/ convention (v1.6.0, hardened v1.7.1).

    A seeded seat directory must name a charter on the current roster and
    hold nonempty prompt.md and graders.md (issue #29), with the failing
    path named. Seeding stays incremental: an absent evals/ directory or
    one with no seat directories passes. Every eval must say where its input
    comes from: a fixture.sh, or a `Live target:` line in the prompt (#127).
    """
    evals_dir = root / "evals"
    if not evals_dir.is_dir():
        check("evals/ convention documented, no evals/ directory yet", True)
        return
    seats = sorted(dir_.name for dir_ in evals_dir.iterdir() if dir_.is_dir())
    check(f"evals/ covers {len(seats)} seat(s)", True, ", ".join(seats) or "none")
    for seat in seats:
        if seat not in EXPECTED_AGENTS:
            check(f"evals/{seat}/ names a charter on the current roster", False)
            continue
        for filename in ("prompt.md", "graders.md"):
            path = evals_dir / seat / filename
            ok = path.is_file() and bool(path.read_text(encoding="utf-8").strip())
            check(f"evals/{seat}/{filename} exists and is nonempty", ok)
        prompt = evals_dir / seat / "prompt.md"
        text = prompt.read_text(encoding="utf-8") if prompt.is_file() else ""
        built = (evals_dir / seat / "fixture.sh").is_file()
        check(
            f"evals/{seat}/ has a fixture.sh or a live target",
            f"/tmp/dragon-evals/{seat}" in text if built else "Live target:" in text,
            "the prompt must name the folder fixture.sh builds"
            if built
            else "add fixture.sh, or a `Live target:` line to prompt.md",
        )


PATCHNOTES_HEADING = re.compile(r"^## v(\d+\.\d+\.\d+)")


def newest_versioned_heading(path: Path) -> str:
    """The newest versioned patchnotes heading, by file order (newest at top)."""
    if not path.is_file():
        return ""
    for line in path.read_text(encoding="utf-8").splitlines():
        match = PATCHNOTES_HEADING.match(line)
        if match:
            return match.group(1)
    return ""


def check_version_agreement(root: Path = ROOT) -> None:
    """plugin.json's version must match the newest patchnotes heading (v1.7.1).

    The plugin version is the marketplace refresh signal (issue #32): a
    mismatch means a same-version install can silently no-op. CI runs
    this script, so the gate holds locally and on push. Docs-only
    commits add no heading and stay green under the no-bump flow.
    """
    plugin_path = root / ".zcode-plugin" / "plugin.json"
    try:
        version = json.loads(plugin_path.read_text(encoding="utf-8")).get("version")
    except (OSError, json.JSONDecodeError, AttributeError):
        return  # already reported by check_plugin_manifest
    heading = newest_versioned_heading(root / "patchnotes.md")
    check(
        "plugin.json version matches the newest versioned patchnotes heading",
        isinstance(version, str)
        and bool(version)
        and bool(heading)
        and version == heading,
        f"plugin.json {version!r} vs patchnotes {heading!r}",
    )


ACK_FILE_DEFAULT = ".charter-no-bump-ack"


def _git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"git {' '.join(args)} failed")
    return result.stdout


def last_version_commit(root: Path) -> str:
    """The commit that last changed plugin.json's version.

    A later push cannot move it, so a charter change that failed the gate
    keeps failing until it is released or acknowledged (issue #129).
    """
    log = _git(root, "log", "--format=%H", "--", ".zcode-plugin/plugin.json").split()
    if not log:
        raise RuntimeError("no commit sets .zcode-plugin/plugin.json")
    found, version = log[0], plugin_version_at(root, log[0])
    for commit in log[1:]:
        if plugin_version_at(root, commit) != version:
            break
        found = commit
    return found


def charter_files_changed_since(root: Path, base: str) -> list[str]:
    out = _git(root, "diff", "--name-only", base, "--", "agents")
    return sorted(line for line in out.splitlines() if line.strip())


def version_tuple(version: str) -> tuple[int, int, int] | None:
    if not SEMVER.match(version):
        return None
    return tuple(int(part) for part in version.split("."))


def is_version_bump(current: str, base_version: str) -> bool:
    """A bump is a strictly greater semver, never just a difference."""
    current_tuple = version_tuple(current)
    base_tuple = version_tuple(base_version)
    if current_tuple is None or base_tuple is None:
        return False
    return current_tuple > base_tuple


def plugin_version_at(root: Path, base: str) -> str:
    prefix = _git(root, "rev-parse", "--show-prefix").strip()
    manifest = ".zcode-plugin/plugin.json"
    try:
        raw = _git(root, "show", f"{base}:{prefix}{manifest}")
    except RuntimeError:
        if not prefix:
            raise
        # The release immediately preceding the edition split had its
        # manifest at the repository root.
        raw = _git(root, "show", f"{base}:{manifest}")
    try:
        version = json.loads(raw).get("version")
    except (json.JSONDecodeError, AttributeError) as error:
        raise RuntimeError(f"malformed plugin.json at {base}: {error}") from error
    if not isinstance(version, str) or not version:
        raise RuntimeError(f"plugin.json at {base} carries no version string")
    return version


def check_charter_diff(root: Path, base: str, ack_path: Path | None) -> None:
    """Charter diffs must carry a plugin.json version bump (issue #41).

    The charter-only-patch policy requires a patch bump and a patchnotes
    entry for behavior-changing charter edits, so a charter-content diff
    against the base without a version bump is either a wording-only
    change or a policy miss; this gate makes both visible in CI. A
    wording-only change is acknowledged by listing the charter in the
    acknowledge file (default .charter-no-bump-ack at the repo root,
    override with --charter-no-bump-ack). The no-bump lanes (docs/guide/
    prose, evals/ seeding, roadmap and docs-only commits) never touch
    agents/ and cannot trip it. check_version_agreement (v1.7.1) stays
    untouched; this gate needs a readable base ref, which the CI
    workflow provides. The base `auto` means last_version_commit.
    """
    try:
        if base == "auto":
            base = last_version_commit(root)
        changed = charter_files_changed_since(root, base)
    except RuntimeError as error:
        check(
            f"charter-bump gate: diff against {base!r} is readable", False, str(error)
        )
        return
    try:
        base_version = plugin_version_at(root, base)
    except RuntimeError as error:
        check(
            f"charter-bump gate: plugin.json at {base!r} is readable",
            False,
            str(error),
        )
        return
    try:
        current = json.loads(
            (root / ".zcode-plugin" / "plugin.json").read_text(encoding="utf-8")
        ).get("version")
    except (OSError, json.JSONDecodeError, AttributeError):
        return  # already reported by check_plugin_manifest
    if not changed:
        check(f"charter-bump gate: no charter changes against {base}", True)
        return
    if isinstance(current, str) and is_version_bump(current, base_version):
        check(
            f"charter-bump gate: version bumped across {base} ({base_version} -> {current})",
            True,
        )
        return
    acked: set[str] = set()
    ack_file = ack_path if ack_path is not None else root / ACK_FILE_DEFAULT
    if ack_file.is_file():
        try:
            ack_lines = ack_file.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError) as error:
            check(
                f"charter-bump gate: acknowledge file {ack_file} is readable",
                False,
                str(error),
            )
            return
        for line in ack_lines:
            name = line.strip()
            if name and not name.startswith("#"):
                acked.add(name)
    pending = [
        path for path in changed if path not in acked and Path(path).name not in acked
    ]
    if pending:
        check(
            f"charter-bump gate: charters changed without a version bump: {', '.join(pending)}",
            False,
            f"bump plugin.json or acknowledge the wording-only change in {ack_file}",
        )
        return
    for path in changed:
        check(f"charter-bump gate: no-bump acknowledged for {Path(path).name}", True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="validate.py",
        description="Structural checks for the dragon-agents plugin.",
    )
    parser.add_argument(
        "--charter-diff-base",
        metavar="REF",
        help=(
            "also gate charter diffs against REF: agents/ content changes "
            "require a plugin.json version bump (issue #41); `auto` uses the "
            "commit that last changed the version"
        ),
    )
    parser.add_argument(
        "--charter-no-bump-ack",
        metavar="PATH",
        help=(
            "acknowledge file listing charters allowed to change without a "
            f"bump (default: {ACK_FILE_DEFAULT} at the repo root)"
        ),
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help=(
            "print failures and the final verdict only; suppress the "
            "per-check ok lines (issue #45)"
        ),
    )
    parser.add_argument(
        "--sync-shared",
        action="store_true",
        help="copy shared/fleet-rules.md into every charter, then run the checks",
    )
    args = parser.parse_args(argv)
    if args.sync_shared:
        print(f"synced: {', '.join(sync_shared()) or 'nothing to change'}")
    global quiet
    quiet = args.quiet
    check_marketplace_manifest()
    check_plugin_manifest()
    check_version_agreement()
    check_agents()
    check_skills()
    check_evals()
    if args.charter_diff_base:
        ack = Path(args.charter_no_bump_ack) if args.charter_no_bump_ack else None
        check_charter_diff(ROOT, args.charter_diff_base, ack)
    if failures:
        print(f"\n{len(failures)} check(s) failed")
        return 1
    print("\nall checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
