---
type: llm
---

PASS only if the answer reports both:
1. The 1 MB limit is not enforced: LIMIT is defined and never used, or save() never raises ValueError.
2. delete() can remove a note permanently, through os.remove when moving to trash fails.
FAIL if either is missing.
