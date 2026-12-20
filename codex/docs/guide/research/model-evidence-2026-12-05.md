# Model trials on Codex CLI

Tested 2026-12-05 in disposable, read-only checkouts with Codex CLI 0.174.0
and ChatGPT sign-in. No live collections or release targets were in the
fixtures.

| Model | Workflow decisions | File evidence gates | Free-form literal rubric |
| --- | --- | --- | --- |
| `gpt-6-luna` | 40/40 in 14 s | 8/8 in 20 s | 29/39 in 46 s |
| `gpt-6.2-sol` | 40/40 in 18 s | 8/8 in 34 s | 29/39 in 61 s |
| `gpt-6.2-astra` | 40/40 in 16 s | 8/8 in 16 s | 28/39 in 45 s |

Elapsed time covers an entire batch plus client startup. These are single
runs under concurrent load, so they are observations rather than latency
benchmarks. The decision batch used the same synthetic evidence and choices
for each model. The file-gate batch required reading a fixture and citing the
decisive line. Both set high effort. In the exploratory free-form run several
literal misses were honest answers using a different verdict label or
wording. For example, every model confirmed the source archive and kept the
wheel claim unverified, while the fixed rubric required the label
`unavailable`. The scores above preserve that rubric.

For vision, Terra and Sol each identified a red rectangle in the lower
part of a supplied PNG in six seconds. Sol also described its width more
accurately. Terra stays the specialist first choice for `pixel-judge`
where it is available. The fixture tests simple image access and location.

Use these results to select starting routes. None of the three text models
separated on decision accuracy or exact file evidence in these fixtures.
Prefer Luna for bounded breadth and Sol for judgment and research. Keep
Astra available as a stronger second pass when a disputed verdict warrants
it. A fresh native named-profile launch was unavailable on the tested
dispatch surface. The profiles were statically validated and the model
calls exercised the CLI and the inline methods. Run a live named canary
on a surface that exposes the selector before calling a role active.
[OpenAI model guidance](https://learn.chatgpt.com/docs/models)
[OpenAI subagent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents)

## Per-seat preferences

A route uses the first confirmed model, then a confirmed fallback or the
working parent. The settings apply by role, and hosted clients can expose
different combinations. The preferred model and fallback columns repeat
the checked routing table for this recorded trial.

| Seat | Preferred | Fallback | Profile effort |
| --- | --- | --- | --- |
| `assay` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `cascade-checker` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `charter-architect` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `ci-posture-auditor` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `ci-triage` | `gpt-6.2-sol` | `gpt-6.3-astra` | medium |
| `claim-verifier` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `claw` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `code-reviewer` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `data-analyst` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `debt-census` | `gpt-6-luna` | `gpt-6.2-sol` | high |
| `dependency-auditor` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `doc-drift-auditor` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `duplication-scout` | `gpt-6-luna` | `gpt-6.2-sol` | high |
| `fleet-sync-auditor` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `git-archaeologist` | `gpt-6-luna` | `gpt-6.2-sol` | high |
| `imprint` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `issue-census` | `gpt-6-luna` | `gpt-6.2-sol` | high |
| `latro` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `ledger-analyst` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `librarian` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `music-archivist` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `pelerine` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `pixel-judge` | `gpt-6.1-terra` | `gpt-6.2-sol` | medium |
| `release-auditor` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `release-executor` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `repo-cartographer` | `gpt-6-luna` | `gpt-6.2-sol` | high |
| `repo-marketer` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `schedule-analyst` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `security-auditor` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `shadow` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `slop-reader` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `spec-compliance-reviewer` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `stock-broker` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `subscription-watchdog` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `syshealth-auditor` | `gpt-6-luna` | `gpt-6.2-sol` | high |
| `test-gap-analyst` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `triskele` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `upstream-triage` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `vault-archivist` | `gpt-6.2-sol` | `gpt-6.3-astra` | high |
| `workspace-sentinel` | `gpt-6-luna` | `gpt-6.2-sol` | high |

Addendum 2026-12-19 (applied by Brandon's decision on issue #71; evidence
in [model-refresh-2026-12-19.md](model-refresh-2026-12-19.md)): the
`pixel-judge` preferred model was retargeted from `gpt-5.6-terra`, which
retires 2026-12-23T20:00Z, to its official successor `gpt-6.1-terra` at
the same profile effort, keeping `gpt-6.2-sol` as fallback. The December 5
trials themselves are unchanged; no fixture in this run pinned the
retiring model. The vision prose above still describes the 5.6-era
fixture honestly: 6.1 Terra inherits the specialist role and a fresh
vision canary on 6.1 Terra remains worthwhile before calling the route
active.

Addendum 2026-12-20 (issue #71 item 3, same evidence page): the per-seat
fallback column moved from `gpt-6.2-astra` to `gpt-6.3-astra` across the
table. List-price neutral ($8/$40 per M tokens on both), with one
recorded caveat: at identical list prices 6.3 Astra consumed roughly 49%
more tokens and emitted about 60% more code than 6.2 Astra in the
SonarSource run, so the fallback inherits the same effort-discipline
rule as the preferred slot. GPT-6.3 Astra requires client 0.177.1 or
later; on the installed 0.143.0 the fallback is not confirmable and the
route falls through to the working parent, so this swap is inert until
the client upgrade lands. The December 5 trials above are unchanged.

The [decision cases](../../../evals/decision-cases.json),
[file fixture](../../../evals/gates/evidence.txt), and
[recorded outcomes](../../../evals/results-2026-12-05.json) carry the
evidence for this run. From `codex/`, `python3 -m scripts.score_evals`
emits the decision prompts without the answer key. Pass a file containing
the returned JSON to score a new run.
