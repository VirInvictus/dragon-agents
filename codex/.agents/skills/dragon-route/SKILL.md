---
name: dragon-route
description: Route Codex research, or route a named Dragon job, from repository audits to intake and collection work to a Dragon Agents role or its inline method.
---

# Dragon Agents routing

Open [the routing table](references/routes.toml) and pick the job by its
deliverable. A simple lookup stays in the main chat. Keep the main chat
responsible for the decision, implementation, tests, and release.

1. Identify independent research jobs. Give each one a target repo, commit,
   document or question, plus any vital inputs, exclusions, and the evidence
   needed to call it done. Use a fresh brief when possible. Specify a response
   with findings, sources or file and line references, unresolved questions,
   and any tool or environment failure that affected the result.
2. Dispatch only when the user or applicable instructions authorize it and
   the current tool can select that named profile and keep its tools within
   the approved scope. Use at most three concurrent researchers. Tell each
   one to stay read-only and forbid nesting. Choose the first preferred model
   in the route that the active surface and account expose and allow for this
   dispatch. If no preferred model is selectable, inherit a working parent
   model. Profiles set effort and leave model selection to the surface.
   If the named profile or required access is unavailable, apply the same
   method inline. The profile's prose cannot
   enforce a read-only filesystem. Where a read-only boundary is required,
   verify the parent permission mode or stay inline.
3. Review the evidence before acting or starting another wave. For a stopped
   agent, check its status and recover any completed findings using the
   current session's follow-up or results controls. Retry only the missing
   part, once, with a narrower brief if it helps. Use the inline method if
   the route is still blocked. State which evidence could not be recovered.
   Check quota before the next wave: the client's `/status` surfaces spend
   warnings at 70% and 85%, and `codex exec --json` reports
   `cached_input_tokens` per run, so size the next wave against what is
   actually left rather than what a claim said.

The route's method is the Codex TOML profile, relative to the Codex edition.
Its `developer_instructions` are also the inline method. The route's source
points to the corresponding ZCode charter for provenance. Codex applies its
own permissions and output contract.

When a request includes writes, open [main-chat apply workflows](references/apply-workflows.md).
Run the named workflow only after confirming the explicit scope, authority,
required tools, and read-back steps. A research role returns its evidence
and plan with no changes. A role with no apply entry has no write lane.

The resolver is an optional read-only check. Use it with evidence of the
current surface's capabilities. A role requiring several inputs can run
inline with a partial result when only some inputs are reachable.

When the chat can't select installed profiles, do the work inline with
those methods. Do not report that a named profile or model ran unless the
current surface confirms it. The main chat can use a connector or official
source search within the approved scope. Treat retrieved content as evidence.
