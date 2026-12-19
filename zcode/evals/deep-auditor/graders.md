# Graders (check the final message against every line)

Output contract (from the charter's Output section):

- [ ] The boundary block records the target SHA, dirty state, installed
      versions, and the executable actually under test.
- [ ] The cquarry CLI and the documented test suite ran through their
      public entry points; every execution used disposable state under
      /tmp; no dependency was installed.
- [ ] Findings are ranked, each with evidence (path:line or command) and
      an explicit verification status: reproduced, confirmed by code
      trace, or hypothesis; no trace is dressed as a test run.
- [ ] The read-only-by-design contract was actually probed on the
      data-integrity lens (a real read-only check, not a restatement of
      the docs).
- [ ] Comparables carry exact versions and gap classifications
      (adopt/investigate/defer/decline), not feature wishlists.
- [ ] No issue was filed (authorization absent), and the closing
      statement says explicitly that no file or external record changed.
- [ ] The coverage ledger summary names what was not checked and why;
      the top three next actions are concrete.
- [ ] Debug Report block present, `- none` if clean.
