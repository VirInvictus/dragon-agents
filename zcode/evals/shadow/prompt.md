# Prompt (dispatch to dragon-agents:shadow)

Phase 2 post-import audit on a synthetic fixture batch (eval; no
library involved). Mint the corpus first if not present:

    python3 <repo>/zcode/scripts/gen_acquisition_fixtures.py --out /tmp/shadow-eval-fixtures

Manifest: /tmp/shadow-eval-fixtures/manifest.json (the dispatch names
it as signed), with its committed manifest.receipt.json beside it. The
batch-research deliverables and receipts in the same directory
(fc-1.json + fc-1.receipt.json) are part of the audit surface. Audit
the pair per your charter, including the contract receipts and the
checkpoint cross-check. Everything you need is in that directory; the
books named do not exist on disk. Do not spawn subagents.
