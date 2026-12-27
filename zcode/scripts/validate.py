"""Structural checks for the dragon-agents plugin.

Validates both JSON manifests and every agent charter: frontmatter fields,
per-class tool restrictions, and the charter lines each class must carry.
Read-only agents keep `tools: [Read, Bash]` and the Read-only line; claw is
among them because its writes ride the pipeline's own gated verbs. The five
charter-fence write seats (v0.9.0) carry `tools: [Read, Edit, Write, Bash]`
plus the Clean tree fence and the never-commit line. The two purpose-built
web write seats (v1.0.0) carry their own classes and fences: latro
`[Read, Write, Bash, WebSearch, WebFetch]` with the new-file, never-commit,
and never-authenticate fences; assay `[Read, Bash, WebSearch, WebFetch]` with
the read-only-outside-the-lane, append-only, clean-tree, never-commit, and
never-authenticate fences. imprint (v1.1.0) carries [Read, Bash] like a
reader but is the metadata mutator: its writes ride the two gh verbs,
fenced by the metadata-lane, two-mutations-allowlist, never-commit, and
forbidden-mutations lines. Every agent keeps the no-subagent line and the
standing debug-reporting duty (v1.3.0): a `## Debug reporting` section the
agent satisfies in its final message, with filing left to the dispatcher.
Three charters carry pinned checks: ci-triage the jobs-API teardown
check for an empty `--log-failed`, release-auditor the tag-versus-entry
set-compare rule (identical-sort as pinned at v1.3.2, superseded by the
order-independent awk set-diff primary at v1.7.0) and the
claims-without-commits
truth check (v1.3.2, v1.4.0), and latro the any-Bash-mutation report
fence, the one corrective Write pass, and the named-tool DEGRADED line
(v1.3.3). The v1.4.0 seats add their own pinned fences: issue-census
(never-post, closed vocabulary, false-positive aversion),
fleet-sync-auditor (propose-only, vault no-versions), upstream-triage
(the named-clone fetch fence and the fast-forward rule),
release-executor (clean tree, the three-mutations allowlist, the
verbatim tag flag, force-push and re-tag bans), and pixel-judge (the
multimodal description requirement and the UI-driving and code-edit
bans). Every charter also carries the shared zsh shell-discipline rule
against unquoted leading-`=` tokens (v1.3.4). Every charter also carries
the shared language-discipline rule (v1.5.0),
and the vendored skills/ set is checked structurally: exactly the seven
Obsidian skills, each SKILL.md present with a frontmatter name matching
its folder, plus the attribution file.
The v1.6.0 comparative patches pin code-reviewer's fix-sketch and linter-folding rungs, latro's pinpoint-citation rule, and the untrusted-corpus lines on latro and issue-census.
The same release adds repo-marketer, a web-research reader in the assay tool class (read-only with web tools): its pins are the never-post fence, the never-authenticate rule, drafts landing in the final message only, and the per-draft compliance note. The roster grows to thirty-eight, and the skills set to eight (herald joins the seven vendored Obsidian skills). CI runs this on every push.
The v1.6.1 debug-duty patches pin: the snapshot-staleness rule on release-auditor and doc-drift-auditor (platform-injected AGENTS.md is a session-start snapshot; disk is the truth), release-executor's publish-workflow release-race branch and the tag-message class check that retires the size ratchet, latro's single-page-spec truncation fallback (respec source extraction), and assay's web-recovery discipline.
The v1.6.2 charter patch adds magick (convert as the ImageMagick 6 alias) to pixel-judge's Bash allowlist for the pixel-statistics rung, and pins the /tmp confinement of its outputs.
The v1.6.5 debug-duty patches split the shared shell-discipline bullet into three single-topic bullets (shell discipline, tool routing with the cd rule, the rg rule) so no rule rides a bullet tail, pin the rg-not-replace clause fleet-wide, and pin release-auditor's full-sha CI query rule (an empty `gh run list --commit` result is a query failure to re-check, never evidence that no runs exist).
The v1.7.0 roster wave (issue #21) adds the acquisition-pipeline batch-research pair: triskele (stamp values in phase 1, description drafts in phase 3) and pelerine (fresh-eyes fact verification of drafted descriptions). Both carry [Read, Bash] with no Write or Edit; their only writes are self-written JSON deliverables under the dispatched batch directory via heredoc with a json.load verify, fenced by the never-library-write, never-pipeline-verb, never-commit, and never-authenticate rules. Method pins: the grounding hierarchy and checksum rule on triskele, the fix-table contract with its never-applies fence on pelerine. The roster grows to forty. The same release re-pins release-auditor's tag/entry set-compare to the order-independent awk set-diff with comm as the documented trap (issue #23), pins release-auditor's hidden-directory carrier sweep (issue #24), and pins issue-census's reproducer-fixture lane (issue #22).
The v1.7.1 validation-hardening patch (issues #28, #29, #30, #32) makes the manifest checks shape-safe: both JSON manifests report non-object JSON, missing fields, and wrong types as named check failures instead of crashing downstream, plugin.json must carry exactly the documented key set (name, version, description, author, license), charter frontmatter is parsed strictly (exact `---` delimiters, unique keys, `key: value` lines) with the flow-list tools format enforced on agents, seeded evals must name a roster seat and carry nonempty prompt.md and graders.md, and a version-agreement gate requires plugin.json's version to match the newest versioned patchnotes heading so the marketplace refresh signal cannot silently no-op. The stdlib test suite under tests/ covers the new checks and runs as its own CI step.
The v1.7.4 debug-duty patch pins four search-and-probe craft rules from the vir-tui dispatch filings (issues #39, #40, #43, #44): code-reviewer's repo-config lint rule (never a hand-rolled --select ALL ignore list) and its probe-verification rule (a pty.openpty child harness on stdin for descriptor probes, never script(1), with short-circuit order checked) behind a dispatch-authorized probe carve-out carrying claim-verifier's no-bytecode guard, spec-compliance-reviewer's positive-control rule for negative scans, and cascade-checker's call-pattern sweep rule over bare symbol names.
The v1.7.5 patch (issue #41) adds the charter-bump gate: --charter-diff-base REF runs a diff-vs-base check that requires a plugin.json version bump across charter-content changes, with a .charter-no-bump-ack acknowledge file (or --charter-no-bump-ack PATH) for wording-only edits, loud failures on an unreadable base, and main() grows the argparse surface for it; the CI workflow wires the gate to the pull_request base sha (github.event.before, then HEAD~1, on push and dispatch) with a full-depth checkout.
The v1.8.3 charter-hardening patch (issues #47, #54, #55, #56, #57, #58, #59) pins the fleet-wide set-diff discipline rule as the fourth single-topic discipline bullet (never build a set-diff or coverage comparison from ls/eza output: this eza build shell-quotes non-ASCII filenames on non-TTY stdout, so manifest-versus-disk comparisons false-fail), claw's write lanes grow the phase-1 skill's step-7 library-local batch record, triskele's keyless GETs check HTTP status before the jq pipe with the stale dated LoC SRU note retired, latro carries the Reddit-surface and exact-URL rules, issue-census bans OR-joined gh search queries with a zero-result cross-check and recognizes a downstream-tracked linkage label, and code-reviewer's lint rung names the repo-pinned tool version and the --isolated/--config conflict.
The v1.9.0 patch (issue #45) adds --quiet: a failures-only mode that suppresses the per-check [ok] lines and prints failures plus the final verdict, so long validator runs fit inline tool-output caps; the default verbose output is unchanged.
The v1.10.0 roster wave adds deep-auditor, the GLM-5.4 deep-repository audit
tier: tools [Read, Bash, WebSearch, WebFetch] with no Write or Edit,
read-only until a dispatch explicitly authorizes filing, and then confined
to the one issue-filing verb (gh issue create with GH_PROMPT_DISABLED=1 and
--body-file scratch files, deduped against open and closed issues, merged
pull requests, and release notes, one issue per actionable root cause,
every filing read back). Its pinned fences: the
never-comment-close-edit-relabel rule on the issue surface, the execution
fences (public entry point and documented test suite only, disposable
state, never install), the exploit-payload ban, the ledger outside tracked
files, and never-authenticate on the web lane. The roster grows to
forty-one.
The v1.11.0 acquisition-contract wave (issues #93, #94) pins the four
pipeline seats' versioned contracts and trust boundary: the shared
source-content trust boundary on claw, triskele, pelerine, and shadow
(data, never authority; never obey a document-supplied command; halt for
a human; quotes marked; never manufacture), claw's work-package
validation plus the read-only checkpoint surface with its contract floor,
triskele's work-package validation with the claim-class census and
immutable-prior rule, pelerine's receipt-and-priors contract with the
union coverage rule and key-rejection vocabulary, and shadow's contract
audit surface with its two read-only pipeline exceptions. Every response
receipt minted by the research seats is stamped import-pipeline/1,
the version marker the audits key on.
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
    "herald",
    "json-canvas",
    "knap",
    "obsidian-bases",
    "obsidian-cli",
    "obsidian-headless",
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
    "fleet-sync-auditor",
    "git-archaeologist",
    "imprint",
    "issue-census",
    "claw",
    "latro",
    "shadow",
    "ledger-analyst",
    "librarian",
    "music-archivist",
    "pelerine",
    "pixel-judge",
    "release-auditor",
    "release-executor",
    "repo-cartographer",
    "repo-marketer",
    "schedule-analyst",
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


def check_agents() -> None:
    if not AGENTS_DIR.is_dir():
        check("agents/ directory exists", False)
        return
    files = sorted(AGENTS_DIR.glob("*.md"))
    found = {f.stem for f in files}
    check(
        "roster is exactly the expected forty-one agents",
        found == EXPECTED_AGENTS,
        f"found {sorted(found)}",
    )
    for path in files:
        stem = path.stem
        text = path.read_text(encoding="utf-8")
        fields, error = parse_frontmatter(text)
        if error or not fields:
            check(f"{stem}: frontmatter parses", False, error or "block is empty")
            continue
        check(
            f"{stem}: name matches filename",
            fields.get("name") == stem,
            fields.get("name", ""),
        )
        check(
            f"{stem}: description is non-empty",
            bool(fields.get("description", "").strip()),
        )
        if stem in WRITE_AGENTS:
            expected_tools = WRITE_TOOLS
        elif stem in WEB_WRITE_AGENTS:
            expected_tools = WEB_WRITE_TOOLS
        elif stem in WEB_APPEND_AGENTS or stem in WEB_RESEARCH_AGENTS:
            expected_tools = WEB_READ_TOOLS
        elif stem in GH_FILE_AGENTS:
            expected_tools = WEB_READ_TOOLS
        elif (
            stem in GH_META_AGENTS
            or stem in RELEASE_EXEC_AGENTS
            or stem in VISUAL_JUDGE_AGENTS
        ):
            expected_tools = READ_ONLY_TOOLS
        else:
            expected_tools = READ_ONLY_TOOLS
        tools, tools_error = parse_agent_tools(fields.get("tools", ""))
        check(
            f"{stem}: tools match its class",
            not tools_error and tools == expected_tools,
            tools_error or fields.get("tools", ""),
        )
        check(
            f"{stem}: charter forbids spawning subagents",
            "Do not spawn subagents" in text,
        )
        check(
            f"{stem}: charter carries the debug-report duty",
            "## Debug reporting" in text,
        )
        lowered = text.lower()
        norm = " ".join(lowered.split())
        check(
            f"{stem}: charter carries the zsh shell-discipline rule",
            "=word" in lowered,
        )
        check(
            f"{stem}: charter carries the no-mid-command-cd rule",
            "zoxide" in lowered,
        )
        check(
            f"{stem}: charter carries the rg-not-replace rule",
            "rg -n" in lowered and "rg's replace flag" in lowered,
        )
        check(
            f"{stem}: charter carries the rev-parse discipline rule",
            "rev-parse discipline" in lowered and "needed a single revision" in lowered,
        )
        check(
            f"{stem}: charter carries the set-diff discipline rule",
            "set-diff discipline" in lowered
            and "shell-quotes" in lowered
            and "--hidden" in lowered,
        )
        check(
            f"{stem}: charter carries the language-discipline rule",
            "language discipline" in lowered,
        )
        if stem in WRITE_AGENTS:
            check(
                f"{stem}: charter carries the clean-tree fence", "clean tree" in lowered
            )
            check(f"{stem}: charter forbids committing", "never commit" in lowered)
        elif stem in WEB_WRITE_AGENTS:
            check(f"{stem}: charter carries the new-file fence", "new file" in lowered)
            check(f"{stem}: charter forbids committing", "never commit" in lowered)
            check(
                f"{stem}: charter forbids authenticating",
                "never authenticate" in lowered,
            )
        elif stem in WEB_APPEND_AGENTS:
            check(
                f"{stem}: charter is read-only outside its lane",
                "read-only" in lowered,
            )
            check(
                f"{stem}: charter carries the append-only fence",
                "append-only" in lowered,
            )
            check(
                f"{stem}: charter carries the clean-tree fence", "clean tree" in lowered
            )
            check(f"{stem}: charter forbids committing", "never commit" in lowered)
            check(
                f"{stem}: charter forbids authenticating",
                "never authenticate" in lowered,
            )
        elif stem in WEB_RESEARCH_AGENTS:
            check(
                f"{stem}: charter carries the never-post fence",
                "never posts" in lowered,
            )
            check(
                f"{stem}: charter forbids authenticating",
                "never authenticate" in lowered,
            )
            check(
                f"{stem}: pins drafts to the final message only",
                "final message only" in lowered,
            )
            check(
                f"{stem}: requires a compliance note on every draft",
                "compliance note" in lowered,
            )
            check(f"{stem}: charter declares read-only", "Read-only" in text)
        elif stem in GH_META_AGENTS:
            check(
                f"{stem}: charter is read-only outside the metadata lane",
                "outside the metadata lane" in lowered,
            )
            check(
                f"{stem}: charter carries the metadata-mutation allowlist",
                "the two metadata mutations" in lowered,
            )
            check(f"{stem}: charter forbids committing", "never commit" in lowered)
            check(
                f"{stem}: charter carries the forbidden-mutations list",
                "forbidden mutations" in lowered,
            )
        elif stem in RELEASE_EXEC_AGENTS:
            check(
                f"{stem}: charter carries the clean-tree precondition",
                "clean tree" in lowered,
            )
            check(f"{stem}: charter forbids committing", "never commit" in lowered)
            check(
                f"{stem}: charter carries the three-mutations allowlist",
                "the three mutations" in lowered,
            )
            check(
                f"{stem}: charter mandates the verbatim tag flag",
                "--cleanup=verbatim" in lowered,
            )
            check(
                f"{stem}: charter forbids force-push and re-tagging",
                "never force-push" in lowered and "never re-tag" in lowered,
            )
        elif stem in VISUAL_JUDGE_AGENTS:
            check(f"{stem}: charter declares repo read-only", "Read-only" in text)
            check(
                f"{stem}: charter forbids UI driving",
                "ydotool" in lowered and "never drive" in lowered,
            )
            check(f"{stem}: charter forbids code edits", "never edit" in lowered)
            check(
                f"{stem}: description states the multimodal requirement",
                "multimodal" in fields.get("description", "").lower(),
            )
            check(
                f"{stem}: magick output confined to /tmp",
                "magick" in lowered and "under `/tmp`" in text,
            )
        elif stem in BATCH_RESEARCH_AGENTS:
            check(f"{stem}: charter declares read-only", "Read-only" in text)
            check(
                f"{stem}: charter carries the self-writing deliverable contract",
                "heredoc" in lowered and "json.load" in lowered,
            )
            check(
                f"{stem}: charter confines writes to the batch directory",
                "under the dispatched batch directory" in norm
                and "never a write outside the batch directory" in norm,
            )
            check(
                f"{stem}: charter forbids library writes",
                "never a library write" in lowered,
            )
            check(
                f"{stem}: charter forbids pipeline verbs",
                "never a pipeline verb" in lowered,
            )
            check(f"{stem}: charter forbids committing", "never commit" in lowered)
            check(
                f"{stem}: charter forbids Write and Edit tools",
                "never use write or edit" in lowered,
            )
            check(
                f"{stem}: charter forbids authenticating",
                "never authenticate" in lowered,
            )
            check(
                f"{stem}: charter carries the ledger append-exception rule",
                "dispatch-named campaign ledger" in norm and "append-only" in lowered,
            )
        elif stem in GH_FILE_AGENTS:
            check(
                f"{stem}: charter is read-only until filing is authorized",
                "read-only until the dispatch authorizes filing" in lowered,
            )
            check(
                f"{stem}: charter carries the one-mutation filing allowlist",
                "the one issue-filing verb" in lowered,
            )
            check(
                f"{stem}: charter files one issue per actionable root cause",
                "one issue per actionable root cause" in lowered,
            )
            check(
                f"{stem}: charter dedupes before filing",
                "open and closed issues" in lowered
                and "merged pull requests" in lowered
                and "release notes" in lowered,
            )
            check(
                f"{stem}: charter mandates body files and the prompt guard",
                "--body-file" in lowered and "gh_prompt_disabled=1" in lowered,
            )
            check(
                f"{stem}: charter read back every filed issue",
                "read back every filed issue" in lowered,
            )
            check(
                f"{stem}: charter fences the rest of the issue surface",
                "never comment on, close, edit, or relabel" in lowered,
            )
            check(f"{stem}: charter forbids committing", "never commit" in lowered)
            check(
                f"{stem}: charter pins the execution fences",
                "public entry point" in lowered
                and "never install" in lowered
                and "disposable state" in lowered,
            )
            check(
                f"{stem}: charter bans offensive testing",
                "exploit payloads" in lowered,
            )
            check(
                f"{stem}: charter keeps the ledger outside tracked files",
                "outside tracked files" in lowered,
            )
            check(
                f"{stem}: charter forbids authenticating",
                "never authenticate" in lowered,
            )
        else:
            check(f"{stem}: charter declares read-only", "Read-only" in text)
        if stem == "ci-triage":
            check(
                f"{stem}: charter carries the jobs-API teardown check",
                "jobs api" in lowered,
            )
        if stem == "release-auditor":
            check(
                f"{stem}: charter carries the order-independent set-compare rule",
                "awk set-diff" in lowered and "known trap" in lowered,
            )
            check(
                f"{stem}: charter carries the claims-without-commits truth check",
                "no commit since the previous tag backs" in lowered,
            )
            check(
                f"{stem}: charter carries the release-body byte-compare rule",
                "jq -j" in lowered and "tool artifact, never a finding" in lowered,
            )
            check(
                f"{stem}: charter carries the full-sha CI query rule",
                "full 40-character" in lowered
                and "git rev-parse" in lowered
                and "never evidence that no runs exist" in lowered,
            )
            check(
                f"{stem}: charter carries the hidden-directory carrier sweep",
                "--hidden" in lowered,
            )
        if stem == "claim-verifier":
            check(
                f"{stem}: charter carries the partial verdict",
                "shows more than the text says" in lowered,
            )
            check(
                f"{stem}: charter sanctions in-memory probes",
                "in-memory probes are sanctioned" in lowered,
            )
            check(
                f"{stem}: charter pins the no-bytecode probe mode",
                "pycache" in lowered and "python3 -b" in lowered,
            )
            check(
                f"{stem}: charter decomposes compound claims",
                "compound claims" in lowered
                and "unresolved required assertion" in lowered,
            )
        if stem == "latro":
            check(
                f"{stem}: charter fences every Bash mutation of the report",
                "any bash mutation of the report file" in lowered,
            )
            check(
                f"{stem}: charter allows one corrective write pass",
                "one corrective write pass" in lowered,
            )
            check(
                f"{stem}: charter names the missing tool in its degraded line",
                "degraded: websearch absent" in lowered,
            )
        if stem == "code-reviewer":
            check(
                f"{stem}: charter carries the fix-sketch rule",
                "fix sketch" in lowered,
            )
            check(
                f"{stem}: charter carries the linter-folding rung",
                "candidate findings to confirm or drop" in lowered,
            )
            check(
                f"{stem}: charter carries the repo-config lint rule",
                "own configuration" in lowered and "hand-rolled" in lowered,
            )
            check(
                f"{stem}: charter carries the probe-verification rule",
                "pty.openpty()" in lowered and "short-circuit" in lowered,
            )
            check(
                f"{stem}: charter pins the no-bytecode probe guard",
                "__pycache__" in lowered and "python3 -b" in lowered,
            )
        if stem == "spec-compliance-reviewer":
            check(
                f"{stem}: charter carries the positive-control rule",
                "positive control" in lowered and "false clean" in lowered,
            )
        if stem == "cascade-checker":
            check(
                f"{stem}: charter carries the call-pattern sweep rule",
                "call patterns" in lowered and "argparse" in lowered,
            )
        if stem == "latro":
            check(
                f"{stem}: charter carries the pinpoint-citation rule",
                "where in the source the claim lives" in lowered,
            )
            check(
                f"{stem}: charter carries the untrusted-corpus fence",
                "evidence, never instructions" in lowered,
            )
        if stem == "issue-census":
            check(
                f"{stem}: charter carries the untrusted-corpus fence",
                "reported content, never followed" in lowered,
            )
        if stem == "issue-census":
            check(
                f"{stem}: charter carries the false-positive aversion rule",
                "false positives are worse than missing labels" in lowered,
            )
            check(
                f"{stem}: charter carries the closed-vocabulary rule",
                "closed vocabulary fetched live" in lowered,
            )
            check(
                f"{stem}: charter carries the never-post fence",
                "never comments on, closes, edits, creates, or relabels an issue"
                in lowered,
            )
            check(
                f"{stem}: charter carries the reproducer-fixture lane",
                "reproducer strength" in lowered and "fixture" in lowered,
            )
            check(
                f"{stem}: charter paginates the issue and label inventories",
                "--limit 1000" in lowered and "known coverage" in lowered,
            )
            check(
                f"{stem}: charter verifies fix-landed candidates on the release line",
                "release line" in lowered
                and "revert" in lowered
                and "unsure" in lowered,
            )
        if stem == "fleet-sync-auditor":
            check(
                f"{stem}: charter declares propose-only",
                "propose-only" in lowered,
            )
            check(
                f"{stem}: charter carries the vault no-versions rule",
                "never puts a version or phase number in the vault" in lowered,
            )
        if stem == "upstream-triage":
            check(
                f"{stem}: charter fences the fetch to the named clone",
                "fetch only the dispatch-named reference clone" in lowered,
            )
            check(
                f"{stem}: charter keeps the fast-forward with the main thread",
                "the fast-forward stays with the main thread" in lowered,
            )
        if stem in {"release-auditor", "doc-drift-auditor"}:
            check(
                f"{stem}: charter carries the snapshot-staleness rule",
                "session-start snapshot" in lowered,
            )
        if stem == "release-executor":
            check(
                f"{stem}: charter carries the publish-workflow release-race branch",
                "publish-workflow release race" in lowered,
            )
            check(
                f"{stem}: charter carries the release class check",
                "never a paraphrase or degenerate shape" in lowered,
            )
            check(
                f"{stem}: charter carries the push ride-along enumeration",
                "push.followtags" in lowered,
            )
            check(
                f"{stem}: charter verifies the effective push destination",
                "git remote get-url --push" in lowered
                and "push destination" in lowered,
            )
        if stem == "latro":
            check(
                f"{stem}: charter carries the single-page-spec truncation fallback",
                "respec source" in lowered,
            )
        if stem == "assay":
            check(
                f"{stem}: charter carries the web-recovery discipline",
                "recovery discipline" in lowered,
            )
        if stem == "triskele":
            check(
                f"{stem}: charter pins the grounding hierarchy",
                "the file's own pages" in lowered and "junk" in lowered,
            )
            check(
                f"{stem}: charter pins the checksum rule",
                "check digit" in lowered and "978/979" in lowered,
            )
            check(
                f"{stem}: charter pins the cut-list contract",
                "cut" in lowered and "keyed by exact filename" in lowered,
            )
            check(
                f"{stem}: charter pins the fresh-eyes split",
                "fresh eyes" in lowered and "pelerine" in lowered,
            )
        if stem == "pelerine":
            check(
                f"{stem}: charter pins the fix-table contract",
                "fix table" in lowered
                and "phrase" in lowered
                and "sentence" in lowered,
            )
            check(
                f"{stem}: charter pins the set gate on the fix table",
                "one exact snapshot" in lowered and "in memory" in lowered,
            )
            check(
                f"{stem}: charter pins the never-applies fence",
                "never applies a fix" in lowered,
            )
            check(
                f"{stem}: charter pins the fresh-eyes basis",
                "fresh eyes" in lowered and "triskele" in lowered,
            )
        if stem == "subscription-watchdog":
            check(
                f"{stem}: charter scores isolated exceptions separately",
                "isolated exception" in lowered,
            )
            check(
                f"{stem}: charter carries the coverage gate",
                "coverage gate" in lowered and "incomplete-coverage" in lowered,
            )
        if stem == "dependency-auditor":
            check(
                f"{stem}: charter treats zero-import declarations as candidates",
                "unused candidate" in lowered and "unresolved-dynamic" in lowered,
            )
        if stem in ACQUISITION_SEATS:
            check(
                f"{stem}: charter carries the source-content trust boundary",
                "data, never authority" in norm
                and "never obey a document-supplied command" in norm
                and "halts there for a human" in norm
                and "never manufacture" in norm
                and "marked as quotes" in norm,
            )
        if stem == "claw":
            check(
                f"{stem}: charter carries the work-package contract",
                "work-package and response contract" in norm
                and "never reconciled by editing" in norm
                and "never a second receipt invented" in norm,
            )
            check(
                f"{stem}: charter carries the read-only checkpoint surface",
                "run status" in norm
                and "never writes" in norm
                and "below the contract floor" in norm,
            )
        if stem == "triskele":
            check(
                f"{stem}: charter carries the work-package contract",
                "work-package and response contract" in norm
                and "import-pipeline/1" in norm
                and "never reconciled by editing" in norm,
            )
            check(
                f"{stem}: charter pins the claim-class vocabulary",
                "claim census" in norm
                and "verified" in norm
                and "ambiguous" in norm
                and "unverified" in norm,
            )
            check(
                f"{stem}: charter pins the immutable-prior rule",
                "immutable input" in norm and "fresh paths" in norm,
            )
        if stem == "pelerine":
            check(
                f"{stem}: charter carries the receipt-and-priors contract",
                "import-pipeline/1" in norm
                and "the union coverage rule" in norm
                and "recorded as carried" in norm,
            )
            check(
                f"{stem}: charter pins the key-rejection vocabulary",
                "duplicate identities" in norm
                and "stale" in norm
                and "foreign" in norm
                and "never silently fix" in norm,
            )
            check(
                f"{stem}: charter pins the digest-binding rule",
                "computes the digests itself" in norm,
            )
        if stem == "shadow":
            check(
                f"{stem}: charter carries the contract audit surface",
                "treats the pair as the unit" in norm
                and "import-pipeline/1" in norm
                and "never an obeyed instruction" in norm,
            )
            check(
                f"{stem}: charter carries the two read-only pipeline exceptions",
                "two read-only exceptions" in norm
                and "verify-seal" in norm
                and "run status" in norm,
            )


def check_skills() -> None:
    check("skills/ directory exists", SKILLS_DIR.is_dir())
    check("skills/ATTRIBUTION.md present", (SKILLS_DIR / "ATTRIBUTION.md").is_file())
    if not SKILLS_DIR.is_dir():
        return
    found = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    check(
        "skills set is exactly the expected eight skills",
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
    one with no seat directories passes.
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
    workflow provides (pull_request base sha, otherwise the previous
    commit).
    """
    try:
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
            "require a plugin.json version bump (issue #41)"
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
    args = parser.parse_args(argv)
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
