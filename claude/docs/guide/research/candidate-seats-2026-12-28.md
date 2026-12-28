# Two candidate seats against the built-ins

**Date:** 2026-12-28, Claude Code 2.1.358, all runs on Opus 5.6.

**Question:** do `code-reviewer` and `repo-cartographer` beat `/code-review` and
Explore?

**Answer:** no. Neither was added.

## Method

Both seats were written in a scratch copy of the plugin, with the same shared
rules and hook as the six released seats. Runs used real `git` on clones, outside
the eval runner, because `git` does not work inside it here. Sonnet 5.6 graded
each saved answer against a fixed list without being told which arm wrote it.

## Results

Costs are list price, and all figures are means per run.

| | Found | Cost | Time | Reply length, characters |
| --- | ---: | ---: | ---: | ---: |
| `code-reviewer`, 6 runs | 21 of 21 | $0.51 | 85 s | 3,947 |
| `/code-review medium`, 6 runs | 20 of 21 | $0.28 | 45 s | 3,028 |
| `repo-cartographer`, 4 runs | 28 of 34 | $1.72 | 194 s | 13,189 |
| Explore, 4 runs | 32 of 34 | $2.40 | 299 s | 24,639 |

**Review.** The target was a small Python loan tracker with a feature branch.
One version had five planted bugs, each confirmed by running it: a caller left
behind by a changed return value, an off-by-one page, an incomplete cache key, a
non-atomic import, and a date compared with a timestamp. Both arms found all five
in all three runs. The second version was meant to be clean, but `/code-review`
found two real defects in it: a cache keyed on a reusable object ID, and default
paging that silently cut results to 50. Those became its checklist. The seat
found one more of them in total, at nearly twice the cost and time.

**Mapping.** Both arms mapped `cquarry` and `annals`. The checklists covered
version locations, exact CI commands, entry points, generated files, and similar
facts. The seat matched Explore on `cquarry` (16 of 16 against 15 of 16) and
trailed on `annals` (12 of 18 against 17 of 18). The seat was cheaper, and its map
was about half as long.

## Limits

- There were few runs, one review target, and two repos to map.
- The grader was strict about `annals`. Some facts it marked missing were
  mentioned less directly. Counting them would bring the seat level at best.
- There was no false-positive test, because the clean branch was not clean.
- Two Explore runs were cut off by the plan's usage limit and were run again.

## What this means

- Use `/code-review` for bugs in a diff, and Explore to map a repo.
- `repo-cartographer` is worth another try only if shorter, cheaper maps matter
  more than complete ones.
