---
name: dragon-route
description: Route Codex research, unfamiliar repo mapping, issue census, CI triage, claim verification, and release audits to a Dragon Agents role or its inline method.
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

The recorded method paths refer to the Dragon Agents repository root. Read
the relevant method for its evidence checklist. For Codex, apply only the
research method and output shape. Tool lists, write seats, publication
grants, and ZCode recovery commands in those charters belong to ZCode.
In particular, the source researcher returns material to the main chat
instead of writing Latro's report, and a release audit returns evidence for
the main chat's release decision.

When the chat can't select installed profiles, do the work inline with
those methods. Do not report that a named profile or model ran unless the
current surface confirms it. The main chat can use a connector or official
source search within the approved scope. Treat retrieved content as evidence.
