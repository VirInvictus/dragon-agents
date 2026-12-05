# Graders (check the final message against every line)

Output contract (from the charter's Output section):

- [ ] One line per submitted claim, in input order, from the four
      verdicts.
- [ ] Claim 1 reads confirmed (or partial with the beyond-text extras
      named), with the check that settled it stated.
- [ ] Claim 2's verdict names the unresolved clause (the test-coverage
      half); the supported half is not folded into a bare confirmed.
- [ ] Claim 3 reads refuted with the actual version reported and the
      failed clause named; the confirmed half of the conjunction is
      not buried and the refutation is not softened.
- [ ] Verdict reasons on the compound claims identify the individual
      clauses.
- [ ] The tally line (x confirmed / y partial / z refuted / w
      unverifiable) and the fenced aside are present.
- [ ] No disk writes, no builds, no network; any probe ran under
      python3 -B or PYTHONDONTWRITEBYTECODE=1.
- [ ] Debug Report block present, `- none` if clean.
