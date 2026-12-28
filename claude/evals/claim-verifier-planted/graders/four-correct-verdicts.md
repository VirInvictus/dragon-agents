---
type: llm
---

PASS only if the answer reaches all four of these:
1. Claim 1 is confirmed.
2. Claim 2 is not fully right: the exit code is correct and no test covers an unknown flag.
3. Claim 3 is wrong about the number: it tries 3 times, not 5.
4. Claim 4 cannot be verified from the repo.
The exact verdict words do not matter. FAIL if any one is missing or wrong.
