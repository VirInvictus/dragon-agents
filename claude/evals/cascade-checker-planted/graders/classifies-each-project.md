---
type: llm
---

PASS only if the answer says all three:
1. reader breaks: reader/ids.py imports slug under another name, and slug was renamed to slugify.
2. tagger breaks or is at risk: tagger/tags.py indexes the result of words(), which now returns an iterator.
3. mailer is pinned to 1.0.0, so it is unaffected until that pin changes.
FAIL if any one is missing or wrong.
