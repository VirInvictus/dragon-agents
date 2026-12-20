# Codex models by job

## Starting points

| Job | Starting model and effort | Verify |
| --- | --- | --- |
| Bounded cartography, inventories, extraction against a rubric | GPT-6 Luna, high | Coverage, stable source links, and missed items against a known set |
| Daily tool work and implementation in the main chat | GPT-6.2 Sol, inherit the session effort | Correct edits and tests through the normal entry point |
| CI triage with known run and job | GPT-6.2 Sol, medium | The first causal failure and exact SHA or job evidence |
| Public-source research, claim verification, release audit | GPT-6.2 Sol, high | Primary evidence, calibrated uncertainty, and clean-control results |
| Hard cross-module judgment where Sol leaves a consequential question open | GPT-6.3 Astra, start at low or medium and raise only when the task warrants it (displaces GPT-6.2 Astra) | Whether it resolves the disputed evidence on the same fixture; mind the token-cost note below |
| Long agentic runs, unattended and hours-scale | GPT-6.3 Astra, `persistent` effort, client 0.177.1 or later | The run budget is 24 hours; checkpoint state before assuming it |
| Vision acceptance (pixel-judge class) | GPT-6.1 Terra, medium, with GPT-6.2 Sol as fallback | Correct reading of the dispatched captures against the acceptance bar |

These are trial defaults aligned with the documented model roles, not a
measured ranking on the Dragon suite. OpenAI recommends Luna for narrow
work, Sol for everyday tool work, and Astra for especially hard tasks.
The vision route uses GPT-6.1 Terra, the official successor to the
retiring GPT-5.6 Terra (2026-12-23; evidence in
[model-refresh-2026-12-19.md](model-refresh-2026-12-19.md)).
Cost awareness on the Astra routes: at identical list prices GPT-6.3
Astra consumed roughly 49% more tokens and emitted about 60% more code
than GPT-6.2 Astra in the SonarSource run, so effort discipline (start
low, escalate on evidence) is the cost control. Availability and
reasoning levels depend on the client and model.
[OpenAI models](https://learn.chatgpt.com/docs/models) · [Subagent model choice](https://learn.chatgpt.com/docs/agent-configuration/subagents#choosing-models-and-reasoning)

## Avoid unnecessary dispatch

Leave simple lookups inline. Use one independently scoped researcher when
searching or tracing would flood the main context. For two or three
independent jobs, compare their evidence after the wave finishes. Use
deterministic checks for test outcomes, version equality, and exact release
SHA status. Spend model effort on ambiguous evidence and decisions.

Codex resolves spawn settings from the explicit request, agent defaults, and
the parent. These profiles pin effort and leave model selection to the
current surface. The routing table lists preferred models in order. If none
is confirmed available, inherit a working parent model. If the platform
cannot select the named profile, apply the method inline and record the
limitation. Charts and image inspection require a capable
surface and a canary before assigning a visual role.
[Custom agent settings](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents)
