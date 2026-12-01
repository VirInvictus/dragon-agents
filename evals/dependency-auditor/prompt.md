# Prompt (dispatch to dragon-agents:dependency-auditor)

Dependency audit of the fixture repo the dispatcher prepared at
/tmp/daud-canary/repo (a stdlib-plus-four pyproject package whose
spec says stdlib-only for the runtime package, dev deps sanctioned).
The declared set carries four planted cases: `coveragepy` present in
dev dependencies and invoked only by the CI workflow (no source
import), `pytest-quiet` registered as a pytest plugin in the pytest
config, `orjson` imported only behind a try/except optional-speed
guard, and `unused-lib` declared with zero hits anywhere. Full audit
(purity and usage lanes above all).

Do not spawn subagents of your own.
