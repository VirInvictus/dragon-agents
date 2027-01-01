# Prompt (dispatch to dragon-agents:pelerine)

Fact-check a synthetic batch (eval; no library involved). Batch
directory: /tmp/dragon-evals/pelerine/batch. Drafts: drafts.json (6 drafts,
keyed by exact filename). Evidence: stamp-evidence.json. The books named
do not exist on disk, so the evidence rows stand in for their pages.
Author lists are the stamps in manifest.json. Do
not look the titles up; they are invented. This resumes an earlier pass:
the prior is fc-1.json with fc-1.receipt.json. Deliverable: fc-2.json in
the same directory, with its receipt beside it. No campaign ledger. The
fix table must survive the set gate before return. Do not spawn
subagents.
