# Claude Code for agentic work: what a Dragon Agents edition should copy, change, and skip

**Report date:** 2026-12-27. **As-of:** every web source was read on
2026-12-27; dated posts carry their own date. Local observations were made the
same day on Claude Code 2.1.358 with Opus 5.6.

**Question:** should this repo carry a Claude Code edition, and if so, what
does current evidence say about its shape?

**Method:** the official docs were downloaded and read as Markdown, then
checked against Anthropic's engineering posts, two papers on context files, and
the public issue tracker. Where a claim could be tested cheaply on this machine,
it was. Source ids `[S-n]` and local ids `[L-n]` are listed at the end.

**Labels:** *Measured* means run here. *Documented* means the vendor says so.
*Reported* means a user filed it and it was not reproduced here. *Inferred*
means reasoning from the others.

> **Update, 2026-12-27, after review:** the catalog is now excluded, and a
> session here starts at 25,890 tokens. `socat` is installed. The first six
> seats and the hook are built; see [the patch notes](../../../patchnotes.md).
> The text below is unchanged.

## Findings first

1. **The workspace catalog is the largest cost on this machine.** A fresh
   session in this repo starts at 97,902 tokens. Excluding
   `~/.gitrepos/AGENTS.md` brings it to 25,857. The file costs 72,045 tokens,
   74% of the start. *Measured* [L-1].
2. **Custom subagents pay that cost again, every time.** The same tiny agent
   starts at 77,796 tokens by default and 4,089 with `omitClaudeMd: true`.
   *Measured* [L-2]. Identical workers also fail to share that block through
   the cache. *Reported* [S-20].
3. **`tools: Read, Bash` is not read-only.** Bash can write files, and the docs
   say so. A prompt that forbids writing is a request. *Documented* [S-1].
4. **A plugin hook can fence one seat without touching the main session.** A
   `PreToolUse` hook that checks `agent_type` blocked a seat's `touch` in default,
   `acceptEdits`, and auto modes, and left the main session's `touch` alone.
   *Measured* [L-3].
5. **That hook fails open unless told otherwise.** A crash, timeout, or missing
   script lets the command run unless the hook sets `"onFailure": "block"`,
   available since 2.1.295. *Documented* [S-2, S-8].
6. **Specialist rosters are not automatically better.** Anthropic reports that
   a single agent with skills often outperformed predefined specialist teams,
   and that forcing delegation raised cost per ticket by about 55% on one
   benchmark. *Documented* [S-12]. This argues for a small roster and for
   seats that are offered, never mandated.
7. **What seats are good for is narrow:** keeping long output out of the main
   chat, running independent work in parallel, and reviewing with fresh eyes.
   They do not make the same model smarter. *Documented* [S-5].
8. **Fresh eyes may leak in auto mode.** Subagents are *reported* to receive the
   user's recent messages. Seats limited to Read, Grep, and Glob were fixed in
   2.1.354 [S-8, S-19]. A one-turn headless test here did not reproduce it for
   either kind of seat [L-6], but the report concerns long interactive sessions.
9. **Long, forceful charters can work against current models.** Anthropic
   removed over 80% of Claude Code's system prompt for Claude 5 models with no
   measurable loss on its coding evals, and measured a "look it up again"
   ritual at about 23% extra cost with no gain. *Documented* [S-11, S-12].
10. **Claude Code has its own plugin eval runner.** `claude plugin eval` runs
    each case with and without the plugin and reports the difference, which is
    the test this edition needs. *Documented* [S-7].

## Verdict

**Build a small edition, with the roster decided by evals.** Do not port all 41
seats.

The five-part charter scorecard from the gemini lane, applied here:

| Criterion | Result | Why |
| --- | --- | --- |
| Context win | Pass, with `omitClaudeMd` | A seat starts near 4,000 tokens. Without the field it starts near 78,000 and loses the advantage. |
| Trigger precision | Pass at small size | Descriptions load every session. Eight fit easily; 41 zcode descriptions total 30,696 characters. |
| Frequency | Likely pass | Seven of the eight pilot seats are named by `issue-sweep`, and sweeps run most weeks across the workspace. No Claude dispatch has been counted yet. |
| Charter fit | Pass, with a hook | Tool lists cannot express read-only Bash. A hook can narrow it. |
| Source stability | Conditional | The product ships several releases a week, and Claude Code access on this machine is a one-month subscription from 2026-12-26. |

The gemini lane was declined on frequency and stability. Frequency looks better
here, because the sweep skills already name these seats. Stability is the weak
point, and it sets two rules: shared guidance stays in `AGENTS.md` and `zcode/`,
and nothing outside `claude/` may depend on `claude/`.

## 1. Instruction files

**Native `AGENTS.md` support exists.** Since 2.1.277 (2026-09-18), a project
with no `CLAUDE.md` has its `AGENTS.md` read instead, including those in parent
directories. A user-level `~/.claude/CLAUDE.md` does not switch this off; a
project `CLAUDE.md` does, by default [S-3, S-8]. No owned repo here has one, so
adding a `CLAUDE.md` would be a step backwards.

This outdates the line in `~/.claude/CLAUDE.md` saying Claude Code may not load
`AGENTS.md` by itself. It does.

**What loads for this repo** [L-1]:

| Setup | Tokens at first request | List-price estimate |
| --- | ---: | ---: |
| As configured | 97,902 | $0.709 |
| Without `~/.gitrepos/AGENTS.md` | 25,857 | $0.115 |
| Also without `~/AGENTS.md` | 24,354 | $0.103 |

Dollar figures are list-price estimates from the CLI. This machine is on a
subscription, so the real cost is plan usage. After the first request the file
is re-read from cache on every later request, at $0.20 per million tokens at
Opus 5.6 list price [S-9]. Across the repo sessions since 2026-12-26 (about
1,319 requests), the catalog accounts for an estimated 95 million of 337 million
cache-read tokens, about 28%. That share assumes the file kept its current size.

**Does the content earn it?** Most of the catalog is dated release history.
Two studies looked at context files in general:

- Gloaguen et al. found no general improvement in task success and over 20%
  more inference cost. Agents followed the instructions, but repository
  overviews did not help [S-15].
- Khatri tested Claude Code and Codex over 288 runs and found no measurable
  change in correctness, bounded to 10 to 15 percentage points [S-16].

Neither measured a cross-repo catalog, and both score bug-fix style tasks.
They do not say rules such as "never push here" are useless; the first paper
says context files are useful for non-standard practices. They do undercut the
case for loading history by default.

**Three ways to fix it:**

| Option | Effect | Trade-off |
| --- | --- | --- |
| `claudeMdExcludes` in `~/.claude/settings.json` | Saves about 72,000 tokens per session start here | Claude no longer sees the catalog unless it opens it. `~/.claude/CLAUDE.md` already points to it. One line, reversible. |
| Move the history out of the catalog | Helps every client that loads it | A larger edit to a file several tools maintain. |
| Leave it | None | Every session and every unguarded custom subagent keeps paying. |

**Recommendation:** exclude it now, and treat trimming it as separate work.

## 2. Subagents

### Fields that matter for a read-only seat

| Field | Use | Reason |
| --- | --- | --- |
| `omitClaudeMd: true` | Always | 4,089 tokens at start instead of 77,796 [L-2]. Needs 2.1.271. |
| `tools` | Always, as an allowlist | Leaving out `Agent` prevents nesting. Leaving out `Edit` and `Write` removes the direct write path. |
| `model` | Leave to inherit until an eval supports a change | An alias such as `opus` follows the parent's version when the family matches. |
| `effort` | Set explicitly | Otherwise a seat inherits the session, which is saved as `high` here. |
| `maxTurns` | Set | A cheap stop for a stuck run. |
| `memory` | Never | It adds Read, Write, and Edit, and those are not confined to the memory folder. |
| `permissionMode`, `hooks`, `mcpServers` | Do not use in a plugin | Plugin agents ignore them. |

All documented in [S-1]. Unknown fields are ignored silently, so a typo in
`omitClaudeMd` would cost 73,000 tokens per run without an error. A validator
should reject any field outside a known list.

### What `omitClaudeMd` takes away

The seat no longer sees repo rules. A nested directory's file can still load
when the seat works there. The dispatch must therefore name the repo root, and
each charter should say to read that repo's own `AGENTS.md` first. The existing
zcode charters already work this way.

Two reports limit how much isolation to assume. The memory index and skill list
have been seen arriving in custom subagents on 2.1.263 [S-17]. And a user could
not confirm from the transcript which files a subagent loaded [S-18]. The token
count is the practical check: the probe here showed the drop directly.

### Limits

- Nesting: three levels by default. Omitting `Agent` stops it per seat;
  `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=1` stops it everywhere [S-1].
- Concurrency: the default rose from 20 to 64 on 2026-12-16 (2.1.349).
  `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS=3` would enforce the house limit, which
  is currently only a sentence in a guidance file [S-1, S-8].
- Subagents cannot use `AskUserQuestion`, so decisions stay in the main chat,
  as house rules already require [S-1].

## 3. Making read-only real

| Layer | Stops | Does not stop |
| --- | --- | --- |
| Charter text | Nothing reliably | Everything |
| `tools` allowlist | Edit, Write, Agent | Any write through Bash |
| `disallowedTools: Bash(git push *)` | Nothing specific: it removes all of Bash | n/a |
| `permissions.deny` rules | Matching commands, in every mode | Other spellings of them; also applies to the main session |
| Plugin `PreToolUse` hook | Whatever the script rejects, per seat | What the script misjudges; crashes, unless `onFailure` is set |
| Bash sandbox | Writes outside the project and temp folders | Writes inside the project |

Sources: [S-1, S-2, S-4, S-6].

**Recommended design:** seats get `Read, Grep, Glob, Bash`, and the plugin
ships one `PreToolUse` hook with these properties:

- matches `Bash`, and `Monitor` commands, which a `Bash` matcher also catches;
- acts only when `agent_type` starts with the plugin's name, so the main
  session is untouched;
- allows a short list of read commands, and rejects output redirection, command
  substitution, and interpreters, instead of trying to list bad commands;
- sets `"onFailure": "block"`;
- has unit tests, including commands that try to get around it.

**What the probe proved** [L-3]: the hook receives `agent_type` as
`plugin:agent`, exit code 2 blocks the call, the seat sees the reason, and the
main session is unaffected. In `acceptEdits` mode a second write, through
`bash -c`, was stopped by the permission system and not by the probe hook, whose
matcher was deliberately simple.

**What it did not prove:** behaviour in `bypassPermissions` mode, which was not
tested. The main-session comparison was made in default mode only. Older
reports say hooks were skipped for subagents. The general one was closed as
completed on 2026-05-29 [S-21]; two about bypass mode were closed as not planned
[S-22, S-23]. Until tested, do not claim the fence holds in bypass mode.

A hook also runs outside the sandbox with full user permissions [S-2, S-6]. The
script must stay small, read only its input, and never execute any part of it.

## 4. Models and effort

| Model | Input / output per million tokens | Cache read | Default effort |
| --- | --- | --- | --- |
| Fable 5.2 | $8 / $40 | $0.20 | high |
| Opus 5.6 | $4 / $20 | $0.20 | medium |
| Sonnet 5.6 | $2 / $10 | $0.10 | medium |
| Haiku 5.5, prompts up to 100,000 tokens | $0.10 / $0.50 | $0.01 | medium |
| Haiku 5.5, longer prompts | $0.50 / $2.50 | $0.05 | medium |

Prices from [S-9], defaults from [S-10]. Claude Code's own default for Fable 5.2
is `medium` [S-24].

- **Effort controls how much checking happens,** not only thinking time. Higher
  levels helped most on security, hardware, and tasks with hidden edge cases.
  They fixed missed edge cases and did not fix a wrong approach [S-13].
- **Opus 5.6 already checks more than 5.5** and can read more than a task needs
  [S-14, S-25]. Effort levels do not carry over between models, so old settings
  need retesting.
- **This machine is saved at `high`** for Opus 5.6. The documented default is
  `medium`. That is a preference, not a fault, but seats should not inherit it
  by accident.
- **Haiku 5.5 is the interesting candidate for extraction seats.** At one
  fortieth of Opus input price, issue listing and CI log reading are worth
  testing on it. No evidence here shows it is good enough yet.

Starting points to test, not settled defaults:

| Seat | Effort | Second arm to test |
| --- | --- | --- |
| `issue-census`, `ci-triage` | medium | Haiku 5.5 |
| `repo-cartographer`, `cascade-checker`, `release-auditor` | medium | Sonnet 5.6 |
| `spec-compliance-reviewer`, `code-reviewer`, `claim-verifier` | high | medium |

## 5. Caching and context

- The main conversation's cache lasts an hour on a subscription. A subagent's
  lasts five minutes unless configured otherwise [S-5].
- Changing model or effort mid-session, or adding MCP servers, can force the
  context to be written again.
- Sessions compact near 400,000 tokens by default on current models. That is
  the recommended setting and needs no change [S-24].
- The advice that subagents exist to protect the context window is listed by
  the docs under "What you can stop doing". Noisy output is still a good reason
  to use one; running out of room rarely is [S-5].
- `/clear` between unrelated tasks remains worthwhile.

## 6. What to change when adapting a charter

| zcode charter content | For Claude |
| --- | --- |
| GLM model pins and language-drift lines | Remove. All 41 charters mention GLM. |
| "Verify twice" style rituals | Remove unless an eval shows they help [S-12]. |
| Capitals and repeated warnings | Replace with one plain line, and put hard limits in the hook [S-5]. |
| Trigger and hand-off boundaries | Keep. They decide whether the right seat runs. |
| Output format with file and line evidence | Keep. |
| "Unavailable" and "could not verify" outcomes | Keep. They stop a gap from looking like a pass. |
| `rg`, zsh, and set-comparison notes | Keep. They describe this machine. |
| Long worked examples | Move to a reference file, or drop. |

For reviewers there is a tension in the evidence. One page says to skip style
and report only gaps that affect correctness [S-5]. Another says "only report
high severity" makes the model report less, and suggests reporting everything
and filtering afterwards [S-26]. The workable reading: name the **kinds** of
finding wanted, have the seat report all of those with a confidence level, and
let the main chat filter.

Review also has to converge. Anthropic found about 59% of what its reviewer kept
flagging had been in the code since its first pass, and capped rounds [S-27]. A
second review of the same change should cover only the new diff.

## 7. Seat by seat

| Seat | Built-in rival | Case for it | Proposal |
| --- | --- | --- | --- |
| `issue-census` | None | Long `gh` output stays out of the chat | Build first |
| `ci-triage` | None | Long logs stay out of the chat | Build first |
| `release-auditor` | None | House release rules, repeated often | Build first |
| `claim-verifier` | None | Fresh eyes | Build first, noting finding 8 |
| `spec-compliance-reviewer` | Partly `/code-review` | Close to the docs' own example of a good custom agent [S-5] | Build first |
| `cascade-checker` | Explore | Knows the house document set | Build first, compare with Explore |
| `repo-cartographer` | Explore | House output format | Build only if it beats Explore |
| `code-reviewer` | `/code-review` | House severity rules | Build only if it beats `/code-review` |

The last two duplicate something Claude Code already ships and maintains. The
approved scope was eight seats. The evidence supports building six, then
letting an eval decide on these two.

## 8. Packaging

- A plugin needs `.claude-plugin/plugin.json`, with `agents/`, `hooks/`, and
  `skills/` beside it [S-28].
- A marketplace added from a **local path loads in place**. Edits take effect
  next session or after `/reload-plugins`, with no version bump and no cache
  refresh. This differs from the zcode flow [S-28].
- Seats appear as `<plugin>:<seat>`. Names starting with `claude-` or
  `anthropic-` are reserved, so the plugin should be `dragon-agents` [S-28].
- The root `marketplace.json` belongs to zcode. A Claude marketplace file would
  sit at `claude/.claude-plugin/marketplace.json`, which avoids any overlap.
  *Inferred*; test before relying on it.
- `claude plugin validate` checks structure only. It passed the zcode agents as
  they are, pins and all [L-4]. A house validator is still needed.
- `claude plugin details` reports what a plugin adds to every session.

## 9. Proving a seat is worth having

`claude plugin eval` needs 2.1.269 or later [S-7, S-8]. It runs each case
several times with and without the plugin and reports the difference.

- **Layout:** `evals/<case>/prompt.md` plus `graders/*.md`. The zcode evals use
  one `graders.md` per case, so they need converting.
- **Isolation:** runs do not load personal or project settings, which makes them
  fair and means fixtures must carry everything the case needs.
- **Bash requires the sandbox,** which needs `bubblewrap` and `socat`. This
  machine has the first and **not the second** [L-5]. Seats that use Bash cannot
  be evaluated until `socat` is installed, which is a dependency decision for
  Brandon.
- **Cost:** runs count against plan usage. `--max-cost-usd` and `--runs` limit
  it.

Every seat needs three cases: a planted problem it must find, a clean control it
must not flag, and missing evidence it must report as missing. A seat ships if
it finds the planted problem at least as often as the rival, never certifies the
bad case as clean, and does not flag the control.

## 10. Recommendations

**In this repo, after review:**

1. Build six seats, then test the other two against their built-in rivals.
2. Require `omitClaudeMd: true`, explicit `effort`, `maxTurns`, and no `Agent`
   or `memory`, and have the validator enforce it.
3. Ship the read-only hook with `onFailure: "block"` and its own tests.
4. Write short charters from the zcode ones; do not copy them.

**Outside this repo, each needing Brandon's decision:**

5. Exclude the workspace catalog with `claudeMdExcludes`.
6. Set the concurrency cap to 3 and the nesting depth to 1 in settings.
7. Install `socat`, so seats that use Bash can be evaluated.
8. Correct the "may not load `AGENTS.md`" line in `~/.claude/CLAUDE.md`.

**Revisit if:** the subscription ends without renewal, two weeks pass with no
real dispatch, or a release changes agent frontmatter or hook semantics.

## Unknowns

- Whether the hook holds in `bypassPermissions` mode.
- Whether any seat beats its built-in rival. Nothing has been evaluated yet.
- Whether Haiku 5.5 or Sonnet 5.6 is good enough for the extraction seats.
- Whether seats receive recent user messages in long interactive auto-mode
  sessions on 2.1.358. The report covers up to 2.1.357, and the test here was
  one headless turn that relied on the seat describing its own context.
- Whether a Claude marketplace file under `claude/` affects ZCode's discovery.
- How plan limits translate to tokens. Dollar figures here are list prices.

## Dead ends

- `claude.dev/blog/<post>` pages extract poorly as HTML. Appending `.md` to the
  address returns clean Markdown.
- Web search found no 2026 Anthropic post devoted to Claude Code subagents. The
  much-cited 90.2% multi-agent gain and 15x token figures come from a June 2025
  post about a research system on Claude 4 models, so they are not used here.
- Community guides on hook bypasses were read only as search extracts. They were
  used to find the issues below and support no claim on their own.
- `claude plugin validate --strict` failed the throwaway probe on
  directory-listing warnings. The probe still loaded and ran.

## Sources

| Id | Source | Supports |
| --- | --- | --- |
| S-1 | <https://code.claude.com/docs/en/sub-agents> | Fields, startup contents, nesting, tool limits |
| S-2 | <https://code.claude.com/docs/en/hooks> | Hook input, exit codes, `onFailure`, security notes |
| S-3 | <https://code.claude.com/docs/en/memory> | `AGENTS.md` loading, `claudeMdExcludes` |
| S-4 | <https://code.claude.com/docs/en/permissions> | Deny rules and their limits, redirections |
| S-5 | <https://code.claude.com/docs/en/best-practices> and [prompt-caching](https://code.claude.com/docs/en/prompt-caching) | When to use subagents, outdated advice, cache lifetimes |
| S-6 | <https://code.claude.com/docs/en/sandboxing> | What the sandbox covers |
| S-7 | <https://code.claude.com/docs/en/plugin-evals> | Eval runner |
| S-8 | <https://code.claude.com/docs/en/changelog> | Versions and dates: 2.1.269, .271, .277, .295, .349, .354 |
| S-9 | <https://platform.claude.com/docs/en/about-claude/pricing> | Prices |
| S-10 | <https://platform.claude.com/docs/en/models/overview> | API default effort |
| S-11 | <https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/> (2026-07-24) | System prompt cut by over 80% |
| S-12 | <https://claude.dev/blog/unhobbling-agent-harnesses/> (2026-12-08) | Rituals 23%, forced delegation 55%, specialist teams |
| S-13 | <https://claude.dev/blog/spending-your-effort/> (2026-09-25) | What effort changes |
| S-14 | <https://claude.dev/blog/getting-the-most-out-of-opus-5-6/> (2026-12-21) | Opus 5.6 checks more; retest effort |
| S-15 | <https://arxiv.org/abs/2602.11988> | Context files: success and cost |
| S-16 | <https://aclanthology.org/2026.realm-1.5/> (abstract only) | Context files on Claude Code and Codex |
| S-17 | [claude-code#92750](https://github.com/anthropics/claude-code/issues/92750), open | Memory index and skill list reaching subagents |
| S-18 | [claude-code#112554](https://github.com/anthropics/claude-code/issues/112554), open | No record of loaded files |
| S-19 | [claude-code#119977](https://github.com/anthropics/claude-code/issues/119977), open | User messages reaching subagents in auto mode |
| S-20 | [claude-code#118930](https://github.com/anthropics/claude-code/issues/118930), open | Instruction block not shared through the cache |
| S-21 | [claude-code#21460](https://github.com/anthropics/claude-code/issues/21460), closed as completed | Hooks skipped for subagents |
| S-22 | [claude-code#43772](https://github.com/anthropics/claude-code/issues/43772), closed as not planned | Hooks in bypass mode |
| S-23 | [claude-code#40580](https://github.com/anthropics/claude-code/issues/40580), closed as not planned | Exit code ignored for subagents |
| S-24 | <https://code.claude.com/docs/en/model-config> | Claude Code effort defaults, compaction |
| S-25 | <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6> | Reads more than needed on some tasks |
| S-26 | <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5> | Review recall; written for Opus 5, not 5.6 |
| S-27 | <https://claude.dev/blog/solving-code-review-at-anthropic/> | Review convergence |
| S-28 | <https://code.claude.com/docs/en/plugins/loading> and the plugin reference pages beside it | Packaging and naming |

Anthropic wrote most of these sources about its own product. The two papers and
the local measurements are the independent evidence.

## Local observations

| Id | What was run |
| --- | --- |
| L-1 | `claude -p "Reply with exactly: ok"` from this repo at low effort, three setups differing only in `claudeMdExcludes`. Tokens are input plus cache read plus cache write. One run each. |
| L-2 | A throwaway plugin agent (`tools: Read, Bash`, Haiku 5.5) told to run `echo hello`, with `omitClaudeMd` true and then false. Figures are the seat's first request. One run each. |
| L-3 | The same plugin with a Python `PreToolUse` hook. Its log showed `agent_type: fence-probe:reader` for the seat and no `agent_type` for the main session. The seat's file was not created; the main session's was. |
| L-4 | `claude plugin validate zcode/agents`: passed. |
| L-5 | `which bwrap socat jq`: `socat` not found. |
| L-6 | Auto mode, Sonnet 5.6, one run per seat type. The prompt held a private marker. Both seats said they saw no user text. The Bash seat's `touch` was blocked by the hook and no file was created. |

The probe lived in a temporary folder and is not part of this repo.
