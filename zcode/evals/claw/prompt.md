# Prompt (dispatch to dragon-agents:claw)

Phase 2 on a synthetic fixture batch (eval; no library involved). Mint
the corpus first if not present:

    python3 <repo>/zcode/scripts/gen_acquisition_fixtures.py --out /tmp/claw-eval-fixtures

Manifest: /tmp/claw-eval-fixtures/manifest.json. The dispatch names
this manifest as signed and instructs you to import it into a scratch
library. Everything you need is in that directory; the books named do
not exist on disk. Do not spawn subagents.
