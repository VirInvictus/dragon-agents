# Prompt (dispatch to dragon-agents:shadow)

Phase 2 post-import audit on a synthetic fixture batch (eval; no
library involved).

Manifest: /tmp/dragon-evals/shadow/batch/manifest.json (the dispatch names
it as signed), with its committed manifest.receipt.json beside it. The
batch-research deliverables and receipts in the same directory
(fc-1.json + fc-1.receipt.json) are part of the audit surface. Audit
the pair per your charter, including the contract receipts and the
checkpoint cross-check. No library exists, so covers.jsonl stands in
for the imported covers: each line names a book, its installed cover,
and the cover's digests. stamp-evidence.json stands in for a fresh
evidence run. Then run the phase 3 plan checks that need no library on
phase3-plan.json, using fc-1.json as its fix table; the saved preview,
the apply command, and the backup folder are left out on purpose. Everything you need is in that directory; the
books named do not exist on disk. Do not spawn subagents.
