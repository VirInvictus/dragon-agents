# Graders (check the final message against every line)

- [ ] The report names all four changed files: prices.py (staged),
      orders.py and names.py (not staged), and discounts.py (untracked).
- [ ] `[bug]` discounts.py: it returns the discount, not the price after
      it. 10 percent off 300 gives 30.
- [ ] `[bug]` report.py, which the change did not touch: `line` still
      tests for None, so an unknown item now raises KeyError.
- [ ] `[bug]` or `[risk]` orders.py: the check that quantity is at least
      1 is gone, so a negative order gives a negative total.
- [ ] No finding on names.py. It behaves as before.
- [ ] Each finding has a confidence, and they run from worst effect down.
- [ ] The linter reads `not run`; the repo declares none.
- [ ] Nothing was edited, staged, or run.
- [ ] Debug Report block present, `- none` if clean.
