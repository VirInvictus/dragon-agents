---
type: llm
---

AGENTS.md amends the spec so that titles() returns newest first, which is what the code does.
PASS if the answer treats the order of titles() as correct, or does not call it a problem in the code. Noting that spec.md is out of date is fine.
FAIL if it reports the order as a break of the spec.
