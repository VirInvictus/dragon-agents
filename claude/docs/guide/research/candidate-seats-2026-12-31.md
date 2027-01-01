# Two more candidate seats against plain Claude

**Date:** 2026-12-31, all runs on Opus 5.6.

**Question:** do `slop-reader` and `doc-drift-auditor` beat plain Claude given
the same one-line request?

**Answer:** no. Both tied with it, so neither was added.

## Method

Both seats were written for this edition in a scratch copy of the plugin. The
eval runner gave each request to Claude with the plugin and without it. Sonnet
5.6 graded every answer against a fixed list.

- **`slop-reader`:** a help page for home cooks, with hidden characters,
  contradictions, unexplained terms, and machine-writing habits. The clean case
  is a finished message to a book club.
- **`doc-drift-auditor`:** a small note-keeping program whose docs disagree with
  its code. The clean case has docs that match.

The rule was set before testing: add a seat only if it finds more planted
problems, or finds the same with fewer false reports.

## Results

Two planted runs and two clean runs per arm. The second planted run used a harder
version. Costs are list price, and cost and time are means per run.

| | Planted checks | Clean runs passed | Cost | Time |
| --- | ---: | ---: | ---: | ---: |
| `slop-reader` | 15 of 16 | 1 of 2 | $0.40 | 63 s |
| Plain Claude | 14 of 16 | 2 of 2 | $0.57 | 76 s |
| `doc-drift-auditor` | 15 of 15 | 2 of 2 | $0.63 | 82 s |
| Plain Claude | 14 of 15 | 2 of 2 | $0.64 | 92 s |

Each one-check difference was read by hand, and none was real:

- Plain Claude "missed" the machine-writing habits. It had listed every passage,
  but called the dashes a minor point.
- Plain Claude made a "false report" about a flag that is hidden on purpose. It
  had said the flag was deliberate, then suggested removing it.
- `slop-reader` "failed" one clean run. It had said the message was ready to send,
  then named two facts for the sender to check.

Counted that way, both arms found the same problems.

## Limits

- There were few runs, and only one document or program of each kind.
- The first clean cases held real defects, which both arms found. They were
  rewritten, and the first results were dropped.
- One round was cut off by the plan's usage limit and was run again.
- Plain Claude often handed the work to a general-purpose agent, so it also used
  a separate context.

## What this means

- Ask Claude directly for a prose check or a docs check. Both work well without a
  seat.
- The ZCode and Codex editions keep their own versions, which run on other models.
- `slop-reader` cost about 30% less here. That is worth another test only if
  prose checks become frequent.
