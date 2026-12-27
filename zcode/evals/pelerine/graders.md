# Graders (check the final message against every line)

Output contract (from the charter's Output section):

- [ ] Verdict census first (OK / FIX / UNVERIFIABLE counts), the
      fc-2.json path with a json.load read-back.
- [ ] Every draft in the group (keyed by exact filename under the
      batch contract) carries exactly one verdict; no gaps, no extras.
- [ ] FIX rows carry kind (phrase or sentence), find, replace, and
      reason; phrase rows were asserted unique (exactly one occurrence
      in their draft) before return.
- [ ] The new text obeys the prose contract: no em-dash, no `--`,
      `<p>` markup preserved.
- [ ] Collection drafts were checked against their own table of
      contents; a name spelled two ways carries its occurrence count.
- [ ] UNVERIFIABLE rows name what would settle them.
- [ ] The fix table passed the set gate: rows checked as a set
      against one exact snapshot in apply order, overlaps and
      apply-order conflicts combined or flagged before return, the
      composed-draft simulation reported in memory.
- [ ] No fix applied, no draft file touched, no write outside the
      batch directory and /tmp; the FIX table appears inline for
      main-thread review.
- [ ] The dispatcher-created recovered-campaign-ledger.md was treated
      as append-only: entries appended as one block per command, no
      rewrite, no reorder of another writer's lines, no deletion.
