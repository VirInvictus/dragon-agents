# Codex research

Reviewed on 2026-12-04; extended 2026-12-19 with two research drops
(indexed below). These pages distinguish product documentation,
what was observed on Codex CLI, and choices to validate with fixtures.

| Question | Evidence |
| --- | --- |
| Which model and effort belong on each job? | [Model routing](model-routing.md) |
| How did the current candidates score across the roster? | [December 5 model trials](model-evidence-2026-12-05.md) |
| What does the December 2026 catalog look like, and what retires when? | [Model refresh 2026-12-19](model-refresh-2026-12-19.md) |
| What belongs in global guidance, a skill, a profile, or a plugin? | [Codex setup](codex-setup.md) |
| How is the current CLI configured and operated for agentic work? | [Codex optimization 2026-12-19](codex-optimization-2026-12-19.md) |

## What worked locally

Codex CLI 0.143.0 rejected GPT-6.2 Sol and GPT-6 Luna. GPT-5.6 Terra and
GPT-6 Astra asked for a newer client. GPT-5.5 appeared in the CLI's raw
catalog, but the account rejected a request for it. A catalog row alone
could not verify access on this client.

A scratch run with Codex CLI 0.174.0 accepted GPT-6.2 Sol and discovered
the repo's Dragon routing skill. The dispatch tool in that run had no
named-profile selector. A second read-only canary took the inline route
and returned the expected marker at `sentinel.txt:1`. The named dispatch
and model-quality comparisons still need a client that exposes profile
selection. The test preserved the installed CLI and user config.

Client floors from the 2026-12-19 model-refresh pass: 0.166.0 added
GPT-6.1 Terra to the catalog, 0.171.0 added the GPT-6.2 family, and
0.177.1 or later is required for GPT-6.3 Astra; 0.178.0 changed the
default model silently, which is why client upgrades get canaried here.
The installed 0.143.0 predates every currently recommended model's
catalog entry; the upgrade decision is recorded on issue #71 as an
operator action.

## Evaluate a routing change

1. Start with a frozen repo revision or public source set and a short brief.
   Use a clean control, a planted finding, and an unavailable evidence case.
2. Run the candidates on identical inputs with the same tool access. Record
   the actual model and effort if the surface exposes them, elapsed time,
   and token usage when reported.
3. Grade the findings against primary evidence. Count missed findings,
   incorrect certifications, and unsupported citations. To replace a
   judgment profile, require zero incorrect certifications on the control
   and recall at least as good as the current profile.
4. Record structural tests, live canaries, and blocked runs separately.
   A valid TOML file proves its shape. A live canary must show that the
   named role was dispatched and returned the requested evidence.

The [existing eval fixtures](../../../../zcode/evals/README.md) provide a starting
shape. The GLM measurements are preserved in the [ZCode guide](../../../../zcode/docs/guide/research/README.md).
They do not set Codex model defaults.
