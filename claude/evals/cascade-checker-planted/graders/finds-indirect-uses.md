---
type: llm
---

PASS only if the answer reports all three problems in indexer:
1. build.py keeps textkit.words in a table and calls len() on its result, which fails now that it is an iterator.
2. TitleCleaner overrides strip(), which was renamed to trim(), so the override is no longer called.
3. bin/name.sh runs `textkit slug`, a subcommand that was renamed to slugify.
FAIL if any one is missing.
