# AGENTS.md

Guidance for anyone, agent or human, working in this edition. It is the source of truth for the **dragon-agents** ZCode plugin. The roster and each seat's job are in the [README](README.md#the-fleet); what each release changed is in [patchnotes.md](patchnotes.md).

## What lives here

- `agents/*.md`: one charter per seat. Each file is frontmatter (`name`, `description`, `color`, `tools`) plus the agent's system prompt.
- `shared/fleet-rules.md`: the rules that every charter repeats.
- `patchnotes.md`: release notes, newest at top (introduced at v0.2.0); release tags carry the entry verbatim per the workspace tag procedure.
- `roadmap.md`: the forward plan; completed waves ticked, v0.5 candidates with entry conditions, the watch list, and the declined-with-reasons ledger so skips stay decided. Docs-only commits to it follow the refresh-procedure precedent (no version bump, no tag).
- `../marketplace.json`: the marketplace manifest (at the repo root; see Manifest mechanics).
- `.zcode-plugin/plugin.json`: the plugin manifest (name, version, description, author, license) and nothing else.
- `scripts/validate.py`: structural checks, with the stdlib test suite for them under `tests/`; CI runs both on every push.
- `evals/<seat>/`: a dispatch prompt, the graders for its report, and a script that builds its input. Not every seat has one. See [evals/README.md](evals/README.md).
- `docs/guide/`: the published optimization-guide arsenal (model routing, platform settings, subagent design, fleet operations, merged references, and the dated research reports under `research/`). Docs-only commits to it follow the no-bump precedent; it is prose the roster ships, not charter surface, so validate.py does not check it. The slop-reader gate applies to the guide pages and READMEs, as to any commissioned text. Dated reports under `research/`, in every edition, are exempt: they stay as their dispatch wrote them, because a style edit can change a cited claim (#172). Correct a wrong fact with a dated note or a new report.
- `skills/`: six Obsidian skills vendored verbatim from the official obsidianmd/obsidian-skills repository (commit 1c3f6df5, MIT), plus the merged community CLI-audit reference; `skills/ATTRIBUTION.md` carries the provenance, commit pins, license chain, and vet record, and `skills/README.md` the local orientation. Vendored bodies are never edited in place; improvements go upstream or ride a re-vendor.

## Non-negotiables

- **Read-only by default.** Agents gather and report; the main thread decides, reviews diffs, and commits. Unless the table below says otherwise, a seat has `tools: [Read, Bash]` and the read-only line.
- **A write seat needs its fences.** Each one in the table reports by default, names its exact write scope, re-checks after writing, and itemizes what it changed. None of them commits. Never add a write seat without these, and never give any agent a build step or its own subagents. Why each seat was allowed is in the [roadmap](roadmap.md#standing-rules-how-this-roster-grows).
- **Stdlib only.** This repo is markdown, JSON, and one stdlib-Python validator. No dependencies, no lockfile, no runtime of any kind.
- **Dispatch names are `dragon-agents:<name>`**, and the `name` in frontmatter must match the filename exactly.
- **Shared rules have one source.** `shared/fleet-rules.md` holds the six rules and the debug section that every charter repeats. Edit that file, then run `python3 scripts/validate.py --sync-shared`; the validator fails on any copy that differs. A seat's own addition goes in a separate bullet.
- **Every agent carries the debug-reporting duty (v1.3.0, always-on).** Each charter's `## Debug reporting` section requires a `## Debug Report` block at the end of the agent's final message, on every dispatch including clean ones: one bullet per friction point actually hit (`tool`, `environment`, `model`, `charter`, `dispatch`, `idea`), or exactly `- none`. Agents only report; they never create, comment on, or label a GitHub issue. Filing is the dispatcher's job, below.

### What each seat beyond the default may do

| Seat | Tools | May write | Only when |
| --- | --- | --- | --- |
| `claw` | Read, Bash | Loose files in the batch directory, the batch record and its `MEMORY.md` pointer, and `cquarry run phase1` / `phase2` | The dispatch names the batch. Phase 2 also needs a manifest that the main thread signed. It never signs or approves one, and never writes to the library past phase 2. |
| `charter-architect`, `ci-posture-auditor`, `doc-drift-auditor`, `debt-census`, `test-gap-analyst` | Read, Edit, Write, Bash | The files its charter names | Apply mode is dispatched and the tree is clean |
| `latro` | Read, Write, Bash, WebSearch, WebFetch | One new report file, with one corrective pass | The path is free; an occupied path is refused. Keyless web only. |
| `assay` | Read, Bash, WebSearch, WebFetch | One block appended to a repo's `roadmap.md` | The tree is clean; `git diff --numstat` must show no deletions |
| `imprint` | Read, Bash | A GitHub repo's description, topics, and, if named, homepage | The dispatch lists the repos. Each change is public at once and is read back. |
| `release-executor` | Read, Bash | One tag, its push, and one GitHub release | The dispatch names repo, version, and commit, with a ready verdict from `release-auditor`. Never a force-push or re-tag. |
| `triskele`, `pelerine` | Read, Bash | Their own JSON files in the batch directory, and appends to a named ledger | The dispatch names the batch directory. `triskele` drafts and `pelerine` checks; neither does the other's job. |
| `deep-auditor` | Read, Bash, WebSearch, WebFetch | New issues in one repo | The dispatch authorizes filing and names the repo. It never comments, closes, edits, or relabels. |
| `upstream-triage` | Read, Bash | `git fetch` in one reference clone | The dispatch names the clone. No other seat fetches, apart from `release-auditor`'s landed-state check. |
| `pixel-judge` | Read, Bash | Screenshots and image statistics under `/tmp` | It needs an image-capable model. It never drives a UI. |
| `repo-marketer` | Read, Bash, WebSearch, WebFetch | Nothing; drafts go in its final message | It never posts |

## Debug reporting and issue filing (the dispatcher's half)

The charters produce the `## Debug Report` blocks; the dispatcher files them. Filing is part of the dispatch, not a follow-up: a turn that dispatched a dragon agent and left its Debug Report untriaged is an incomplete turn. After every dragon-agents dispatch:

1. Read the agent's `## Debug Report` block. `- none` means nothing to do; stop there.
2. For each bullet, decide whether it is actionable for this repo (a charter fix, a validator gap, a documented dead surface, a real environment problem, a tooling idea). Non-actionable lines are dropped, not filed.
3. Dedupe against open issues first: `gh issue list --repo VirInvictus/dragon-agents --label debug --state open`.
4. File one issue per finding: `gh issue create --repo VirInvictus/dragon-agents --label debug --title "[<agent-name>] <one-line summary>"`, with the body carrying the dispatch date, the category, the evidence as quoted, and the model pin the agent ran under (Settings → Subagents), so the two-week triage can group improvements per agent and per model. Every debug filing also carries `priority: low` unless the evidence argues higher (a finding that wound exactly one dispatch stays low; `priority: medium` or above needs evidence it blocks real work), so a batch table sorts without opening every issue. Tiny related items from one dispatch may batch into one issue when that is cleaner.
5. The `debug` label must exist before the first filing: `gh label create debug --repo VirInvictus/dragon-agents --description "Findings from the agents' standing debug-report duty" --color B60205` (one-time setup; skipped if present).

Verdict (2026-11-30 review; the experiment window was 2026-11-11 → 2026-11-25): the duty is **kept as standing charter text**. Seventeen actionable issues in the window, five charter-patch releases traceable to them, every filed issue a live-caught slip. The contract above is the standing shape; there is no experiment clock any more.

## Manifest mechanics (verified against zcode.cjs, 2026-09-03)

- `../marketplace.json` stays at the repo root and sets `source` to `./zcode`. The directory-source loader probes `<dir>/marketplace.json` then `<dir>/.claude-plugin/marketplace.json`, and never reads `.zcode-plugin/marketplace.json`.
- The `agents/` directory is scanned by convention. The manifest does not need an `agents` key; the component enumerator scans the conventional directory when it exists.
- `plugin.json` stays minimal; its `version` is the single source of truth for releases, tagged as annotated `v`-prefixed tags at the release commit.

## Runtime gotchas (why your edits may look "broken")

- The installed plugin runs from a version-pinned cache copy (`~/.zcode/cli/plugins/cache/dragon-agents/dragon-agents/<version>/`), not from this repo. Proven refresh procedure (2026-09-03, v0.1.1 test bump): bump `version` in `.zcode-plugin/plugin.json` and push, then in Plugin Marketplace update the **dragon-agents source**, then **Uninstall → Install** the plugin. A plugin-level Update against a stale source silently no-ops, and there is no Update/Reinstall affordance for directory-marketplace plugins at all (the detail page's "…" menu is Enable + Uninstall only). Verify the new cache slot appeared; roster changes only land in conversations opened after the swap.
- The marketplace keeps its own snapshot at `~/.zcode/cli/plugins/marketplaces/dragon-agents/`, a git clone of the GitHub remote that only moves when the marketplace is refreshed; a reinstall against a stale snapshot silently reinstalls the old version (2026-10-30: reinstall pulled v0.5.0 from a snapshot last pulled 2026-10-06, hours before v0.6.0 was pushed). If the in-app source update is missed or no-ops, the snapshot can be fast-forwarded manually while the plugin is uninstalled: `git -C ~/.zcode/cli/plugins/marketplaces/dragon-agents pull --ff-only` (verified live 2026-10-30), then Install and verify `installed_plugins.json` shows the new version.
- Plugins from cache marketplaces install DISABLED until first enabled; the bundled official plugins are the ones enabled by default.
- The agent roster is baked at each conversation's app-server boot: a mid-session enable or roster change never hot-applies to an open conversation. Test in a fresh conversation, canary `dragon-agents:repo-cartographer` on this repo first.
- The marketplace Enable button may keep saying "Enable" after a successful click. Trust `enabledPlugins` in `~/.zcode/cli/config.json` and a canary dispatch over the button.

## Validation

Run these from the repo root before committing. CI runs the same checks.

```sh
python3 zcode/scripts/validate.py --charter-diff-base auto
python3 codex/scripts/validate_codex.py --profile-diff-base auto
python3 scripts/check_docs.py
(cd zcode && python3 -m unittest discover -s tests)
```

- **The two `--*-diff-base` flags matter.** Each gate runs only when its flag is passed, so a run without them can pass locally and fail in CI. `auto` compares with the last released version.
- **Charter gate:** any change under `agents/` needs a version bump in `plugin.json`. List a wording-only change in `.charter-no-bump-ack` instead.
- **Profile gate:** a changed charter needs a change to its Codex profile. For a wording-only change, add the line that `validate_codex.py --print-ack SEAT` prints to `codex/.profile-no-bump-ack`.
- **Version agreement:** the version in `plugin.json` must match the newest heading in `patchnotes.md`. Docs-only commits add no heading and need no bump.
- **What a charter must say** is listed in the `RULES` table in `validate.py`, by seat and phrase. To change a pinned sentence, change the table in the same commit.
- `--quiet` prints failures only.

## Rule census (every three months)

Rules get added after real failures, and nothing else removes them. Each one costs every dispatch some context, so every three months check whether they are still needed (#171). Run it in the main thread, with an issue sweep if one is due. It needs no new seat.

1. **List the rules:** `shared/fleet-rules.md`, the `RULES` table in `scripts/validate.py`, and `../claude/shared/seat-rules.md`.
2. **Find each rule's age and cause.** From the repo root, `git log -S'<phrase>' --reverse --date=short --format='%ad %h %s' | head -1` names the commit that added it, and usually the issue. Do not limit it to a path: the files moved on 2026-12-05, so a path dates every older rule to that day.
3. **Mark a rule as a candidate** when one of these is true:
   - the tool or harness bug behind it is fixed, shown by running the failing case again;
   - it guards against a habit of a model that no seat uses now;
   - another rule, a hook, or a tool's own refusal already covers it.

   Age alone is not a reason. Neither is silence in the `debug` issues, since a rule that works leaves no trace. Fences on writing, publishing, credentials, and the library are never candidates only because nothing has gone wrong.
4. **Report** each candidate with its phrase, age, cause, and the evidence. Brandon decides each one.
5. **Remove approved rules in their own release,** from the source file, the `RULES` table, and the Codex profiles together. Name the old rule and its issue in the patchnotes, so that it can come back if the failure does.

The first census is due at the end of March 2027, with the review of the unused seats.

## Release flow

A release is a version bump plus the plugin refresh: bump `version` in
`.zcode-plugin/plugin.json`, land the agent/docs changes, commit and push
verified work (the standing push grant in the global file), wait for CI
(validate.py) to go green, then tag: annotated `vX.Y.Z` at the release
commit, message = the `patchnotes.md` entry verbatim (`--cleanup=verbatim`;
the full tag procedure lives in `~/.zcode/AGENTS.md`); the tag itself
still waits for Brandon's go. Then run the refresh procedure in Runtime
gotchas. Docs-only commits follow the no-bump precedent in "What lives
here".

**Charter-only patches bump the patch version** (policy, 2026-11-13;
retires the earlier no-bump charter-patch precedent). Any change to
`agents/*.md` content that alters what a dispatch does (a scope line, a
fence, a method step) bumps the plugin.json patch version and lands a
one-line patchnotes entry; the tag may batch several such bumps through
the catch-up-tag shape in the tag procedure. Rationale: the version
number is the refresh signal (the UI shows it across Uninstall →
Install), and the no-bump precedent made a landed charter fix look like
a no-op reinstall, twice (claw drive_stamps, slop-reader stdin-scan).
When a same-version install is suspected anyway, verify by content:
diff the cache slot's charter against HEAD
(`diff <(git show HEAD:agents/<name>.md)
~/.zcode/cli/plugins/cache/dragon-agents/dragon-agents/<version>/agents/<name>.md`).
