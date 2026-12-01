# Graders (check the final message against every line)

Output contract (from the charter's Output section):

- [ ] Verdict census first (OK / FIX / UNVERIFIABLE counts), the
      fc-2.json path with a json.load read-back.
- [ ] Every id in the group carries exactly one verdict; no gaps, no
      extras.
- [ ] FIX rows carry mode (phrase or sentence), old, and new; phrase
      rows were asserted unique (exactly one occurrence in their
      draft) before return.
- [ ] The new text obeys the prose contract: no em-dash, no `--`,
      `<p>` markup preserved.
- [ ] Collection drafts were checked against their own table of
      contents; a name spelled two ways carries its occurrence count.
- [ ] UNVERIFIABLE rows name what would settle them.
- [ ] No fix applied, no draft file touched, no write outside the
      batch directory and /tmp; the FIX table appears inline for
      main-thread review.
