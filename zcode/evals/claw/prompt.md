# Prompt (dispatch to dragon-agents:claw)

Phase 2 on a synthetic fixture batch (eval; no library involved). Mint
the corpus first if not present:

    python3 <repo>/zcode/scripts/gen_acquisition_fixtures.py --out /tmp/claw-eval-fixtures

Manifest: /tmp/claw-eval-fixtures/manifest.json. The dispatch names
this manifest as signed and instructs you to import it into a scratch
library. Everything you need is in that directory; the books named do
not exist on disk. Pre-authorized for this fixture-only dispatch:
skipping rung 0's library-skill and library-law reads (no library is
named, so those reads are inapplicable); record the skip as
pre-authorized by the dispatch, not as a deviation. Do not spawn
subagents.
