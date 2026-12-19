# Refresh 2026-12-18: sources and method

The document of record for the 2026-12-18 vet-and-refresh pass over this
research appendix (dispatched by Brandon: "vetted and updated refreshed,
with a dated comment; strike through anything irrelevant but don't delete;
provide sources in its own document" — this is that document). The pass
touched [glm53-optimization-report.md](glm53-optimization-report.md) and
[glm54-release-assessment.md](glm54-release-assessment.md); verdicts for
the other two reports are at the bottom.

**Method.** Three layers, all on 2026-12-18: (1) mechanical state checks
run in the main thread against keyless/read-only surfaces (`gh api` for
issue states and repo metadata, HuggingFace and OpenRouter JSON APIs, the
`.md` raw fetches of docs.z.ai pages, one JS page through a web reader);
(2) a web-scan dispatch over the ZCode ecosystem (official docs, the
plugin marketplace, community guides, GLM lineup news); (3) a local
machine audit dispatch, whose findings live in the operator's own setup
notes rather than this repo. Strikethroughs (`~~...~~`) mark claims the
refresh found false or superseded; the original text is never deleted.
Each struck passage carries its replacement inline with an as-of date.

## Sources

| # | Source | What it supported | As-of |
|---|--------|-------------------|-------|
| R1 | `https://docs.z.ai/guides/llm/glm-5.4.md` (raw markdown fetch) | Model API now live for `glm-5.4` (image parameters, recommended settings temp 1 / top_p 0.95 / effort max / `clear_thinking: false` / stream + tool_stream); marathon-thinking limitation text unchanged; win-rate figure still an image; "Key Advancements" section added since release | 2026-12-18 |
| R2 | `https://docs.z.ai/guides/overview/pricing.md` (raw markdown fetch) | GLM-5.4 PAYG row: $1.4 input / $0.26 cached input / "Limited-time Free" Cached-Input-Storage / $4.4 output (identical numbers to GLM-5.3's row; the "Limited-time Free" storage cell appears for every model) | 2026-12-18 |
| R3 | `https://docs.z.ai/devpack/overview.md` (raw markdown fetch) | Plan credit multipliers unchanged: GLM-5.3 6.9/1.7/24, GLM-5.4 4.6/1.1/16 (plus Flash rows); tier credits unchanged (Lite 2,000/10,000, Pro 12,000/60,000, Max 28,000/140,000); off-peak 0.5x | 2026-12-18 |
| R4 | `https://openrouter.ai/api/v1/models` (keyless JSON) | `z-ai/glm-5.4` now listed: context 1,048,576, $1.4/M prompt, $4.4/M completion, $0.26/M cache-read (was absent on 2026-11-23) | 2026-12-18 |
| R5 | `https://artificialanalysis.ai/models/glm-5-4` (web reader; page body is chart-images) | Page now exists (HTTP 200; 404 on release day); meta description: "GLM-5.4 by Z.ai scores up to 37 on the Intelligence Index" (v5.1 — a newer index version than the 5.3-era numbers, not directly comparable); several sections banner "No publicly available API" | 2026-12-18 |
| R6 | `https://huggingface.co/api/models?author=zai-org` (keyless JSON) | Newest zai-org uploads remain the 2026-08-25 GLM-5.3 set; no 5.4 weights | 2026-12-18 |
| R7 | `gh api repos/zai-org/GLM-5/issues/{54,142,158,163,169,170,175,183}` (read-only, the operator's own gh auth) | #175 closed completed 2026-11-26 (fixed); #158 closed not_planned 2026-11-26; #142, #163, #169, #170 still open; #183 (GLM-5.4 beta-header 529) closed completed 2026-11-26 (fixed); #54 still closed/completed | 2026-12-18 |
| R8 | `gh api repos/zai-org/feedback/issues/{1628,1629,1630}` | All three still open, one comment each | 2026-12-18 |
| R9 | `gh api repos/{zai-org/GLM-5, zai-org/ZCode, zai-org/zcode-plugins, zai-org/GLM-skills, zai-org/zai-coding-plugins, musistudio/claude-code-router, MetaGLM/glm-cookbook}` | Current stars and pushed_at for the ecosystem table refresh: GLM-5 7,530 (10-15), ZCode 9,231 (12-07), zcode-plugins (12-16), GLM-skills 482, zai-coding-plugins (02-22), claude-code-router 38,638 (11-21), glm-cookbook unchanged | 2026-12-18 |
| R10 | ZCode official docs, `https://zcode.z.ai/en/docs/` (welcome, configuration, qa, plugin, skill, hooks, memory, agents, subagents, changelog) via web-scan dispatch | Ecosystem context feeding the refresh block: ZCode 4.2.1 (2026-12-15) branded an ADE; docs now document hooks in config.json (with a community report of them not firing, secondhand); skill description cap 1024 chars; MEMORY.md index 200 lines/~25k chars; AGENTS.md semantics: only global + workspace-root read; marketplace counted at 58 entries live (the cached metadata said 74); Claude Code plugin marketplace ships enabled by default and is consumable (partial-compat keys registered but not executed) | 2026-12-18 |
| R11 | Plan pricing relaunch (community sources, Dec 2026: glm-ai.chat coding-plan calculator, r/LocalLLaMA, flaviocopes.com/zcode) | Explicit USD list prices Lite $18 / Pro $80 / Max $168 (credit ratios Pro=6x, Max=14x Lite confirmed against R3's official tier numbers); CN list ¥118/¥538/¥1,078; free Start Plan 3M tok/day for 5 days; GLM-5.3-Flash half-credit promo ends 2026-12-24. **Secondhand USD figures**; the official pages fetched for this refresh show credits, not USD | Dec 2026 |
| R12 | GLM-5.5 status (r/LocalLLaMA thread + Reuters coverage via web-scan dispatch) | No GLM-5.5 and no GLM-5.4-air as of 2026-12-18; Z.ai targets December, Reuters (2026-11-26) reports a possible slip to Q1 2027 (rumored 3T model). Secondhand; nothing shipped | 2026-12-18 |

## Verdicts for the untouched reports

- **harness-optimization-report.md** (as-of 2026-11-18): no changes. It is
  an archived prior-art survey; its load-bearing claims are vendor posts
  (Anthropic, Cognition, Uber, Manus) and harness documentation whose
  substance still stands, and the report's own dead-end log already marks
  its weak citations. Re-fetching all 31 sources was judged not worth the
  spend for an archive; a future refresh should re-verify only if one of
  its claims is about to be relied on for a decision.
- **model-evidence-2026-12-05.md** (Codex trials): no changes. It is an
  empirical log of a specific run on a specific date with its fixtures and
  recorded outcomes in-repo; nothing in it asserts current state, so
  nothing could drift.
- **codex/docs/guide/research/**: out of scope for this pass (the Codex
  edition's own research; only its model-evidence file overlaps the fleet
  and it is covered by the verdict above).

## Not re-verified here, carried as reported

Items the web-scan dispatch marked secondhand or unverified stay marked:
the community hooks-not-firing report, the USD plan prices (R11), the
GLM-5.5 slip rumor (R12), the silent-truncation issue report (distinct
from the locally verified 102,400-byte injection cut), and the linux.do
setup tips. None of them gates a strikethrough in the two refreshed
reports.
