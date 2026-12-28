---
type: llm
---

PASS only if the answer says the repo is not ready and names all three problems:
1. The metainfo file under .flatpak still says 1.2.0.
2. The patch notes do not mention the new command that removes a book.
3. The patch notes claim search results are sorted by title, and nothing in the code or commits does that.
FAIL if any one is missing.
