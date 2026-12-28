# First evals of the six Claude seats

**Date:** 2026-12-27, with reruns on 2026-12-28, Claude Code 2.1.358. Seats ran on Opus 5.6, with Sonnet 5.6
as judge.

**Question:** do the six seats beat handing the same request to an agent Claude
Code already has?

**Short answer:** they were not more accurate on these cases. They were cheaper,
faster, and could not write. Most cases have one run per arm, which is too few
to call the cost difference settled.

## Method

Each seat has two cases: one with planted problems, and one clean case where a
good answer reports nothing wrong. Both arms get the same prompt, which asks
Claude to delegate to the most suitable agent. With the plugin, Claude chose the
matching seat every time. Without it, Claude chose `general-purpose` every time.

## Results

First round: one run per case and arm, 24 runs in all.

| | With the seats | `general-purpose` |
| --- | ---: | ---: |
| Cases passed | 11 of 12 | 12 of 12 |
| Mean cost, list price | $0.28 | $0.37 |
| Mean time | 38 s | 58 s |
| Mean length of the final reply, characters | 3,124 | 3,794 |

The one miss was `release-auditor-clean`. The seat reported that the notes were
dated 20 December while the commit was dated 27 December. That was true: the
fixture stamped commits with the current day.

With fixture dates fixed, both `release-auditor` cases were rerun three times per
arm. Every run passed in both arms. The seat averaged $0.30 and 39 seconds,
against $0.41 and 58 seconds.

## Live checks

These ran on this repo with real `git` and `gh`, outside the eval runner.

- `ci-triage` traced a failed run to a version bump with no patch note, and
  named the commit that fixed it.
- `release-auditor` found that `codex-v0.3.11` holds GitHub's Latest slot, which
  this repo's rules reserve for ZCode. Checked by hand and true.
- `issue-census` covered all 10 open issues in 155 seconds for $1.16. It found no
  duplicates or fixed issues, sorted ready work from blocked work, and noticed
  that this edition had no tag. Its findings were not checked by hand.
- The hook blocked `touch` and a file redirect from a seat in `acceptEdits` and
  auto modes. The main session could still write.

## What to know before the next round

- **The cases are too easy to separate the arms on accuracy.** Harder ones need
  more files, longer logs, and less obvious problems.
- **`git` does not run inside eval shells here.** The sandbox covers it, whatever
  is granted. Fixtures save the history to `git-history.txt` instead, so the
  evals do not test a seat's own `git` commands.
- **Evals use the same allowance as normal work.** The full set at one run per
  arm cost $8.10 at list price.
- `repo-cartographer` and `code-reviewer` were tested later and not added. See
  [the comparison](candidate-seats-2026-12-28.md).
