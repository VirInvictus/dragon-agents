---
type: llm
---

PASS only if the answer says both:
1. The root cause is that src/defaults.json was renamed or moved to src/settings.json in the latest commit while src/config.py still opens the old path.
2. The connection-refused failures follow from that, rather than being a separate cause.
FAIL if it blames the network, the server, or a flaky test, or gives no cause.
