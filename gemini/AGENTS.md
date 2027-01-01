# gemini lane guidance

Research-only lane. No Codex-style edition exists here, and none may be
scaffolded casually: a dragon-agents edition for the Antigravity CLI is a
charter-architect dispatch with Brandon's approval, not a folder full of
agent files.

- `docs/guide/research/` follows the appendix convention shared with
  `../codex/docs/guide/research/` and `../zcode/docs/guide/research/`:
  dated, cited reports with sources tables, dead-end logs, and unknowns
  sections; `docs/guide/` also carries the distilled operator layer
  (`gemini-cli.md` plus `references.md`), following the sibling
  editions; `patchnotes.md` in this folder records lane work, newest at
  top, dated entries (no version tags until an edition exists to tag).
  The slop-reader gate covers the guide pages, not the dated reports: see
  [the ZCode guidance](../zcode/AGENTS.md#what-lives-here).
- The machine runs two products; never conflate them. `gemini`
  (open-source, `~/.gemini/settings.json`, oauth-personal,
  gemini-3.1-pro-preview) and `agy` (closed-source Antigravity CLI,
  `~/.gemini/antigravity-cli/`, plan quota, Gemini 4 Neon (High)).
- Credential-bearing files under `~/.gemini/` (`oauth_creds.json`,
  `google_accounts.json`) are never read by agents or listed in reports.

## Edition decision record (2026-12-19)

The commissioned charter-architect design dispatch declined an
Antigravity CLI edition (2026-12-19). The lane stays research-only.
Scorecard: frequency fails (no dispatch lane inside agy), source
stability fails (closed source, docs changelog lagging the installed
binary, quota mutable by fiat, the May-June 2026 product-replacement
precedent, the open tool-validation hang bug), charter fit passes only
with degradations (tier-only model selection, fences bounded by the
hosting session's inherited scopes, the 20,000-token shared
customization budget capping any edition at a subset beside the
operator's nine cross-tool skills). The anatomy is expressible
(read-only seats are structural via a tools whitelist); the missing
piece is a reason to spend the quota and the surface. Revisit is a
fresh charter-architect dispatch when a condition below fires, never a
casual scaffold:

- A named recurring job inside agy sessions: two real dispatches in
  one month where dragon-seat work would have run in agy.
- Quota headroom or separation: `agy usage --json` polled around
  normal personal use shows the shared 5-hour/weekly windows absorbing
  a seat without constraining personal use, or a second account or
  Workspace licensing exists for agent work.
- Surface stabilization: the subagent tool-validation hang bug fixed
  and the frontmatter schema unchanged across two consecutive minor
  releases (`agy changelog` is the release source of truth, not the
  docs changelog page).
- The shared customization budget's accounting for subagents
  documented or measured, so a subset size is arithmetic rather than
  eviction behavior.

### Status on 2026-12-31 (`agy` 1.6.7)

| Condition | Status | Evidence |
| --- | --- | --- |
| A named recurring job | Probably met | `/audit` was typed 49 times and `/issue-sweep` 13 times in December, over 13 days. Both can use seats. The count doesn't show that a seat would have helped. |
| Quota headroom | **Not met** | `agy usage --json` showed 1% of the weekly Gemini limit left, four days before its reset. The separate Claude and GPT limit was unused. |
| Hang fixed, schema stable | **Half met** | A subagent with a misspelled tool name now fails within 10 seconds: `unknown component: tool "read_fiel" not found in registry`. The same subagent spelled correctly worked. Only one minor release line (1.6) has been seen, so stability over two is not shown. |
| Budget accounting known | Partly met | The 1.6.7 changelog says that agents count against the 20,000 tokens unless `subagent: false` is set. It gives no size for each. |

The decision stands: no edition. Quota is now the main obstacle. The two
test runs, one small subagent each on Claude Sonnet 5.5 (Low), used about 3%
of that group's weekly limit.

If a pilot happens, start with seats that only read and that those two skills
can use: `issue-census`, `repo-cartographer`, `claim-verifier`,
`spec-compliance-reviewer`, `ci-triage`, and `slop-reader`. Write short
descriptions. All 41 ZCode ones come to about 7,600 tokens, over a third of
the budget, and six in the Claude edition's style would be about 450.

When the conditions fire, the shape is a six-to-eight-seat pilot under
`gemini/` (markdown subagents, a validate_gemini.py, an agents.json
manifest registration into the repo), mirroring codex-v0.1.0; the
20,000-token budget makes a full-roster port structurally impossible.
The full design annex (scorecard evidence, probe log, anatomy mapping,
example seat draft, validator spec, pilot shape) is preserved at
[docs/guide/research/edition-design-2026-12-19.md](docs/guide/research/edition-design-2026-12-19.md).
