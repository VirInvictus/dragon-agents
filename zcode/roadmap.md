# Roadmap

Forward plan for the dragon-agents roster: what shipped, what could ship
next and under what conditions, and what was declined with reasons so no
future session re-litigates it. [patchnotes.md](patchnotes.md) has the
latest release.

## Standing rules (how this roster grows)

- **Research-first waves.** Every candidate faces the five-criterion
  scorecard before chartering: context win (keeps big output out of the
  main thread), trigger precision (sharp, non-overlapping description),
  frequency (roughly weekly real use), charter fit (read-only default;
  for a write seat, fence-fit: report-only default, a named scope, never
  a commit, no builds beyond dispatch consent), and source stability
  (the surface will not rot next quarter). Evidence base recorded under
  "Records kept here".
- **The non-negotiables hold at every version, as amended twice:**
  agents stay read-only by default, no nesting, and this repo stays
  stdlib-only markdown and JSON. Write capability is chartered only.
  claw (v0.8.0, Brandon's amendment of 2026-11-10) writes through
  tool-side structural gates (backup-dir outside the tree, an
  HMAC-sealed manifest the agent itself may never seal,
  refuse-beyond-the-approved-list, one rolled-back transaction) on
  loose-file blast radius, and the seal plus every ungated library write
  stay with the main thread. The five charter-fence seats (v0.9.0,
  Brandon's amendment of 2026-11-11: charter-architect,
  ci-posture-auditor, doc-drift-auditor, debt-census, test-gap-analyst)
  carry `tools: [Read, Edit, Write, Bash]` under the fence model:
  report-only default, a clean-tree precondition, a named write scope,
  never a commit, re-verification after applying, an itemized report.
  Two purpose-built write seats followed at v1.0.0 (Brandon's request,
  2026-11-11): latro writes one new cited report file per dispatch (no
  Edit tool, occupied path refused: existing prose is structurally
  unreachable, keyless web only), and assay appends one dated goals
  block to a repo's roadmap.md (quoted-heredoc append, clean-tree
  precondition, numstat re-verify with zero deletions and
  byte-identical originals).
  A third purpose-built seat followed at v1.1.0 (Brandon's request):
  imprint carries [Read, Bash] with its writes confined to the two gh
  metadata verbs (repo description and topics), propose-by-default,
  apply only against dispatch-enumerated repos, read-back verified;
  the writes are external and publish instantly, so the itemized
  before/after report is the audit trail and its before-state the
  rollback record.
  A fourth external-mutation seat followed at v1.4.0 (Brandon's
  explicit post-saturation appetite, recorded 2026-11-18):
  release-executor carries [Read, Bash] with its writes confined to the
  three release mutations plus the single tag push (scratch files under
  /tmp, the annotated --cleanup=verbatim tag, the GitHub Release),
  propose-by-default, apply only against a dispatch-enumerated
  repo+version+release-commit triple that carries release-auditor's
  ready verdict, a clean-tree precondition, never force-push, never
  re-tag, never a commit, and per-mutation read-backs; the v1.2.0
  write-axis saturation verdict bound that survey's slate, not later
  dispatcher-approved seats, and the fence discipline is unchanged.
  pixel-judge (v1.4.0) is the roster's first multimodal charter: tools
  [Read, Bash], read-only over repositories, self-capture confined to
  region-scoped grim under /tmp, and UI driving forbidden absolutely.
  A third external-mutation seat followed at v1.10.0 (Brandon's mission
  spec): deep-auditor carries [Read, Bash, WebSearch, WebFetch] and is
  read-only until a dispatch authorizes filing; its writes are confined to
  the one issue-filing verb (gh issue create in the dispatch-named repo,
  bodies from scratch files, deduped against open and closed issues,
  merged pull requests, and release notes, every filing read back), and it
  never comments on, closes, edits, or relabels anything.
  The seven judges and gates (claim-verifier, shadow, code-reviewer,
  spec-compliance-reviewer, security-auditor, slop-reader, and v1.4.0's
  pixel-judge, the multimodal acceptance judge) stay read-only;
  builders, executors, and orchestrators without fences
  remain excluded by charter, not by oversight.
- **Modes before agents.** A candidate expressible as a mode of an
  existing agent prefers the mode unless trigger precision genuinely
  suffers.
- **Probe surfaces live before chartering.** Both waves so far were
  corrected by live probing (Stooq's JavaScript wall, the www.sec.gov
  block, a nonexistent hledger flag, duckdb's sqlite extension story);
  chartering from memory is how dead endpoints get documented as live.
- **Activation is part of every release:** marketplace source Update,
  Uninstall → Install, cache-slot verify, app relaunch, canary dispatch,
  and the full model re-pin (a reinstall wipes every pin). The pass is
  Brandon's; the release is not done until it has happened.
- **evals/ is the standing eval convention (v1.6.0).** Per seat,
  evals/<seat>/prompt.md holds a realistic dispatch prompt and
  evals/<seat>/graders.md asserts the charter's Output contract shapes;
  seeding is incremental (an empty evals/ passes; a seeded seat must
  name a roster charter and carry both files nonempty, enforced since
  v1.7.1), and new seats are
  expected to seed at least the canary prompt when their release can
  carry the file.
- **Roster candidates go through charter-architect.** When a candidate's
  entry condition fires, dispatch the architect to scorecard it and
  draft the kit; no charter gets hand-written in the main thread
  anymore.

## Completed

- [x] v0.1.0 and v0.1.1 (2026-09-03): plugin bootstrap, six core agents,
      the marketplace refresh procedure proven.
- [x] v0.2.0 and v0.2.1 (2026-09-20): ten agents from the workspace
      blitz retrospective (roster 16); CI hardened to the house shape;
      patchnotes and the full-entry tag procedure adopted.
- [x] v0.3.0 (2026-10-05): stock-broker, the first non-repo researcher;
      keyless source ladder verified live (EDGAR via data+efts, Yahoo
      chart, Nasdaq, FRED; Stooq and the www host documented dead).
- [x] v0.4.0 (2026-10-05): ledger-analyst, librarian, data-analyst,
      security-auditor from the researched scorecard (roster 21); the
      duckdb sqlite extension pre-installed so read-only attaches work
      offline; slop-reader precision fixes folded in before tagging.
- [x] v0.5.0 (2026-10-05): charter-architect, the meta lane (roster
      22). It drafts new agents and their release kits; from here,
      roster candidates dispatch through it before any charter is
      hand-written.
- [x] v0.6.0 (2026-10-05): syshealth-auditor, the machine lane
      (roster 23), drafted by charter-architect on its first live
      dispatch. Both entry conditions settled by live probing:
      `borg info` is passphrase-gated in agent shells (state reads
      chartered instead, the rbw passcommand fenced), and the
      sentinel mode-vs-agent call resolved to a new agent (repo-state
      and machine-state triggers share no corpus or allowlist).
- [x] v0.7.0 (2026-10-30): music-archivist, the second collection seat
      (roster 24), drafted by charter-architect; the librarian pattern
      applied to the music tree through lattice's read-only audits, with
      librarian reworked in the same wave to sharpen the trigger split.
      Probing fenced two default-write landmines (--extractArt,
      --genreTidy-build) and fixed the charter on `--output -`.
- [x] v0.7.1 (2026-10-30): portability hardening of the two collection
      seats (roster unchanged). librarian and music-archivist open with
      a rung 0 environment probe, resolve their library through the
      tools' own source-verified contracts (cquarry's find_db chain;
      lattice's config roots), return first-class not-applicable
      verdicts naming the providing packages, and carry generalized
      descriptions while this machine's paths stay the documented
      anchors. Probing fenced a real landmine: a non-TTY lattice with
      no root silently scans the current directory, and an unmounted
      configured root falls to that same fallback.
- [x] v0.8.2 (2026-11-11): workspace-sentinel learns the
      release-census check (pushed tags with no GitHub Release rank as
      findings; archived repos reported release-blocked), cited to the
      same-day 184-release backfill. The forward fix lives in the
      release skill's step 9 and the workspace tag procedure; the
      sentinel is the recurring guard.
- [x] v0.9.0 (2026-11-11): the second founding-rule amendment, Brandon's
      write-forward pass. Five audit-and-fix seats gain chartered write
      lanes under the fence model (report-only default, clean-tree
      precondition, named scope, never a commit, re-verify after
      applying, itemized report): charter-architect lands its own
      approved release kits, ci-posture-auditor writes the CI hardening
      (tightening only), doc-drift-auditor fixes mechanical drift,
      debt-census removes named census items, test-gap-analyst writes
      and runs the named missing tests (production code never touched).
      Roster unchanged at 26; the six judges and gates stay read-only;
      librarian and music-archivist stay fenced and the phase-3 decline
      stands. Model pins move with the writes: ci-posture-auditor,
      debt-census, and test-gap-analyst flip Flash to GLM-5.3 (the
      anything-that-writes rule). charter-architect's own upgrade was
      the one main-thread hand edit, applied first so the lane could
      exist.
- [x] v1.0.0 (2026-11-11): the first purpose-built write agents (roster 28),
      drafted by charter-architect from Brandon's write-forward brief: latro,
      the research-report writer (web tools in frontmatter, one new cited
      file per dispatch, keyless ladder over arXiv, Crossref, and OpenLibrary,
      DEGRADED fallback), and assay, the grader (five-metric repo report
      cards with an append-only, numstat-verified roadmap goals block;
      read-only idea grading on the four criteria with web prior art). The
      watch-list web-researcher entry fired and shipped as latro. Two
      brief-mates scored and declined (ledger below). Both new seats pinned
      GLM-5.3 per the anything-that-writes rule. slop-reader gains
      second-order sign families in the same release (compensation and
      evasion patterns, plus house-style calibration).
- [x] v1.1.0 (2026-11-11): imprint, the GitHub-metadata seat (roster 29),
      drafted by charter-architect from Brandon's request. First agent
      whose writes are external: they publish to github.com instantly
      with no local diff, so the fence is propose-default,
      dispatch-enumerated apply, per-mutation read-back, and the
      itemized before/after as the only audit trail. validate.py learns
      the metadata-mutator class (tools stay [Read, Bash]; fence
      literals: metadata lane, two-mutations allowlist, never-commit,
      forbidden-mutations). "GitHub tags" read as GitHub Topics; the
      docs-prose decline stands (bounded grounded metadata fields, not
      commissioned prose). Fleet propose chartered from the start; fleet
      apply must enumerate.
- [x] v1.2.0 (2026-11-11): schedule-analyst, the school-and-schedule
      lane (roster 30), drafted by charter-architect from the
      suite-completion gap survey. The survey's baseline named weekly
      school work (td, gcalcli, the Sunday D2L sweep) as the one
      recurring domain with no seat, firing the watch-list condition.
      td 5.10.0 verified rung by rung (stats hidden from help but
      live; JSON priority inverted against the UI); gcalcli 4.5.1
      chartered in its verified-degraded state (event queries fail
      invalid_grant until the stored session is refreshed; td-only
      meanwhile, the ledger-analyst precedent). The survey's other
      verdicts: the write axis is saturated; the catalog reconciler
      declined (ledger); dependency-apply and kindle-sync deferred
      (watch list); emulation and ML seats declined (ledger).
- [x] v1.3.0 (2026-11-11): the standing debug-reporting duty, all
      thirty charters (roster unchanged, no tool changes). Every
      dispatch ends with a `## Debug Report` block: one bullet per
      friction point actually hit in six categories (tool,
      environment, model, charter, dispatch, idea), or `- none` on a
      clean run. Agents report; the dispatcher files (one issue per
      actionable finding, deduped, `debug` label, model pin stamped
      in the body per the AGENTS.md contract), so imprint's
      forbidden-mutations fence and the issues-triage decline stand.
      validate.py enforces the section on every charter. Filed as a
      two-week experiment; the review decides keep, strip, or refine.
- [x] v1.3.1–v1.3.4 (2026-11-13 → 2026-11-18): the charter-patch run
      from the standing debug-report duty, batched under the 2026-11-13
      policy: sentinel's latest-tag re-verify and sweep-end
      reconciliation (#2), ci-triage's jobs-API teardown check (#3),
      release-auditor's identical-sort set-compare (#4), latro's
      exhaustive Bash-write fence, corrective Write pass, and named-tool
      DEGRADED line (#5, #6), and the zsh shell-discipline line on all
      thirty charters (#7). The 2026-11-25 review still owns the duty
      verdict.
- [x] v1.4.0 (2026-11-18): the issue-and-propagation wave (roster 35:
      twenty-four read-only, ten write seats, one multimodal judge),
      drafted by charter-architect from the roster-expansion campaign
      (a 28-source prior-art report, a workflow-corpus sweep, and usage
      mining). issue-census fires the issues-triage decline's revisit
      condition (the workflow went issue-driven: the debug-report
      duty, the CalibreQuarry release log, opends's gating issues); its
      fences follow the Anthropic triage-issue pattern (closed
      vocabulary, dup-vs-open, false-positive aversion, closure never
      model-side, never a post, on-demand only). fleet-sync-auditor is
      the sync-reference-docs skill's four tiers as a propose-only
      audit (the catalog-reconciler decline stands; tier 3 curated; the
      vault never carries versions). upstream-triage carries the
      roster's narrowest fetch exception (the named reference clone
      only, remote-tracking refs only, pinned in validate.py) because
      commit content needs objects and ls-remote shows only the tip.
      release-executor is the write axis's first post-saturation seat
      (propose-first, enumerated apply with release-auditor's ready
      verdict, three mutations plus the tag push, verbatim tags,
      per-mutation read-backs, never force-push, never re-tag) on
      Brandon's explicit 2026-11-18 appetite; the fence discipline is
      unchanged. pixel-judge is the first multimodal charter:
      non-document visuals from handed-in captures, JSON verdicts
      against a stated acceptance bar, region-scoped grim self-capture
      to /tmp only (probed live; Catagotchi's KWin gotcha documents the
      handed-in path), ydotool forbidden absolutely. release-auditor
      gains the claims-without-commits truth check (the pre-release
      cross-check now runs both ways).
- [x] v1.5.0 (2026-11-18): the life-domains wave (roster 37:
      twenty-six read-only, ten write seats, one multimodal judge),
      drafted by charter-architect from the skills-ecosystem and
      stealable-seats research pair (69 sources across two reports).
      vault-archivist is the az9713 /vault-health pattern as a seat:
      read-only vault hygiene against the vault's own conventions,
      with the buildwithclaude connection-agent lane folded into its
      method as a proposals-only rung (modes-before-agents) rather
      than a separate seat. Probing found the enumerator trap the
      charter now pins: the reference vault's .gitignore hides the
      daily journal and eight personal notes from fd and partially
      from rg, so rung 0 reconciles three universes before any count.
      subscription-watchdog is the community subscription-audit
      pattern over manually exported statement CSVs, deterministic
      awk/sort clustering with the encrypted-finance, no-bank-API,
      and no-mail fences absolute; it ships dormant (the
      ledger-analyst precedent) and lights up when statement exports
      exist (Dependencies below). The shared language-discipline line
      lands on all thirty-seven charters, pinned in validate.py like
      the v1.3.4 shell line before it; the history is the
      optimization-guide self-audit's not-applied list (a GLM-lineage
      language switch that survives context resets), promoted from
      the v1.4.1 candidate into this wave. skills/ vendors the seven
      official Obsidian skills (obsidianmd/obsidian-skills, commit
      1c3f6df5, MIT) with ATTRIBUTION and the vet record shaped by
      the Snyk ToxicSkills numbers (36.82 percent of 3,984 community
      skills flawed, 76 malicious); validate.py gains the structural
      check.
- [x] v1.6.0 (2026-11-18): the comparative-design and marketing wave
      (roster 38: twenty-seven read-only, ten write seats, one
      multimodal judge), drafted by charter-architect from the
      repo-marketing research report (37 sources, the campaign's second
      leg after v1.5.0's 69-source pair). repo-marketer is the launch
      desk: placement analysis against live channel rules and the repo's
      maturity, an explicit where-not-to-post list, channel-native
      drafts from repo artifacts (demonstrate-don't-claim, honest
      maturity, per-channel compliance notes, claims traced),
      similar-projects research via the keyless hn.algolia.com API,
      the paid-ad rubric with arithmetic, and the measurability plan;
      read-only with web tools (the assay class), never posts, never
      authenticates, drafts in the final message only. Probing fenced
      Reddit's walled rules routes (curl 302s to login; WebFetch route
      plus unverified marking chartered instead) and verified HN,
      Lobsters, Changelog, and TWIR rules surfaces clean. skills/herald
      (main-thread authored) lands beside the vendored seven; the same
      release carries the comparative-design report's charter patches,
      the evals/ convention, and a README rebuilt for readability.
- [x] v1.6.1 (2026-11-20): the second debug-duty charter-patch batch
      (#8-#11): snapshot-staleness rules on release-auditor,
      doc-drift-auditor, and charter-architect; release-executor's
      publish-workflow release-race branch; the tag-message class check
      retiring the thickness size ratchet (release-executor and
      release-auditor); latro's single-page-spec truncation fallback;
      and assay's web-recovery discipline, all pinned in validate.py.
- [x] v1.6.2 (2026-11-20): the pixel-judge magick pixel-statistics rung
      (#12): `magick` (`convert` as the ImageMagick 6 alias) joins the
      Bash allowlist, outputs fenced to `/tmp`, the faint/missing/ghost
      claim requires its measured numbers, and validate.py pins the
      confinement.
- [x] v1.6.3 (2026-11-23): the third debug-duty charter-patch batch
      (#14, #15): the fleet shell-discipline line gains the
      no-mid-command-`cd` rule (absolute paths for files, `git -C`
      and `gh -R` for repos and hosts; zoxide's doctor warning
      documented as dispatch-output noise), and release-executor's
      push step learns `push.followTags` (the reachability
      enumeration before the push: annotated tags merged at the
      release commit minus the remote's, a stop on un-minted
      ride-alongs, disclosed siblings in multi-tag dispatches,
      per-ref read-backs), both pinned in validate.py.
- [x] v1.6.4 (2026-11-24): the fourth debug-duty charter-patch batch
      (#16, #17): release-auditor's sweep method gains the
      GitHub-release-body byte-compare rule (`jq -j` or strip the
      trailing newline on both sides; `jq -r`'s appended newline
      fakes a blank-line delta that is a tool artifact, never a
      finding), and claim-verifier gains the `partial` verdict (true
      as stated, the evidence shows more than the text says) plus the
      sanctioned in-memory probe fence (pure-function calls,
      `BytesIO`, mocked I/O; no disk writes, no network), all pinned
      in validate.py.
- [x] v1.6.5 (2026-11-30): the fifth debug-duty charter-patch batch
      (#18, #19, #20): the shared shell-discipline bullet splits into
      three single-topic bullets so no rule rides a bullet tail (the
      2026-11-24 slip that broke the v1.6.3 cd rule twice hit its tail
      sentence), the rg-not-replace rule joins the fleet-pinned clauses
      (`rg -n` for line numbers; `rg -r` is rg's replace flag and
      silently rewrites matched output while exiting 0), and
      release-auditor's CI step requires the full 40-character sha with
      an empty result treated as a query failure to re-check, never "no
      runs"; all pinned in validate.py.
- [x] The debug-reporting experiment review (2026-11-30; window was
      2026-11-11 → 2026-11-25): the issue-sweep triage of every open
      `debug` issue was the review; verdict KEEP as standing charter
      text (twenty-one actionable issues in the window, five
      charter-patch releases traceable to them, every one a live-caught
      slip), and the AGENTS.md filing contract converts to standing
      unchanged.
- [x] v1.7.0 (2026-11-30): the batch-research wave (roster 40:
      twenty-seven read-only, twelve write seats, one multimodal
      judge), drafted by charter-architect from issue #21 (the
      2026-11-24 wave's fleet-gap finding). triskele absorbs the
      phase-1 stamp-research fleets and the phase-3 drafting fleets
      (two modes, the assay pattern); pelerine absorbs the 5.4b
      fresh-eyes fact-check fleets. Both write only self-made JSON
      deliverables under the dispatched batch directory (heredoc plus
      json.load verify, the claw fence shape at deliverable
      blast radius), keyless catalogue GETs only; LoC SRU probed dead
      from this network (timeout, chartered best-effort), OpenLibrary
      verified live. The docs-prose decline's revisit condition fired
      for the library-batch lane (scoped supersession, ledger below);
      the phase-3 curation decline and the write-axis fences are
      untouched. Four debug-duty fixes ride the same release (#22
      census reproducer-fixture lane, #23 awk set-diff as the
      set-compare primary, #24 the hidden-directory carrier sweep,
      #25 the LoC dead-surface record).
- [x] v1.7.1 (2026-12-01): the validation-and-eval hardening batch
      (#28, #29, #30, #32; no charter changes): shape-safe manifest
      checks with the exact documented plugin.json key set, strict
      frontmatter parsing on agent charters (vendored skills stay
      lenient so a re-vendor never reds CI), flow-list tools format
      enforced, seeded evals requiring a roster seat plus nonempty
      prompt.md and graders.md, the plugin-version/patchnotes-heading
      agreement gate (the refresh signal cannot silently no-op), and
      the new tests/ suite running as its own CI step (45 tests). The
      release-auditor canary aligns with the v1.7.0 awk set-diff. The
      #32 charter-diff flagging half is deferred to #41.
- [x] v1.7.2 (2026-12-01): the charter-correctness batch (#26, #31,
      #33, #36, #42), five seats: release-executor verifies the
      effective push destination before minting a tag (one push URL,
      the repo the dispatch named, REFUSED before any mutation
      otherwise), triskele and pelerine resolve the shared campaign
      ledger write conflict (the dispatch-named ledger is the one
      append-only write exception, dispatcher-created ledgers
      append-only, absent ones created by first append, never outside
      the batch-directory-and-/tmp envelope), pelerine verifies the
      fix table as a set (one exact snapshot, overlaps and apply
      order simulated in memory, never-applies untouched),
      subscription-watchdog infers recurrence before scoring a
      missing cycle (isolated exceptions scored separately, the
      coverage gate outranks the MISSED call), and release-auditor
      verifies count claims by counting static definitions (#42, its
      own debug-report finding). New eval canaries for
      release-executor and subscription-watchdog; the triskele and
      pelerine canaries grade the ledger discipline and the set gate.
- [x] v1.7.3 (2026-12-01): the method-upgrade batch (#27, #35, #34,
      #37), three seats: issue-census paginates every inventory
      (explicit ceilings, `gh api --paginate` escalation with pull
      requests excluded, incomplete collections reporting known
      coverage) and verifies fix-already-landed candidates on the
      release line (reverts, branch containment, the symptom at HEAD,
      shipped and current-branch statuses with separate evidence),
      claim-verifier decomposes compound claims clause by clause with
      the defined aggregation (a counterexample refutes the
      conjunction, an unresolved required assertion leaves the claim
      unverifiable, `partial` meaning preserved), and
      dependency-auditor treats zero-import declarations as unused
      candidates only (traced through CI, scripts and entry points,
      plugin metadata, and feature-gated callers; dynamic usage is
      `unresolved-dynamic`, never `unused`). New eval canaries for
      issue-census, claim-verifier, and dependency-auditor.
- [x] v1.7.4 (2026-12-01): the search-and-probe craft batch (#39, #40,
      #43, #44), three seats from the vir-tui dispatch debug reports,
      all pinned in validate.py: code-reviewer lints under the repo's
      own configuration, never a hand-rolled `--select ALL` (#44), and
      verifies probes before trusting them (a pty.openpty child harness
      on stdin for descriptor probes, never `script(1)`, short-circuit
      order checked) (#39); spec-compliance-reviewer gives every
      negative scan a positive control (#40); cascade-checker sweeps
      call patterns over bare symbol names and globs module paths
      rather than guessing them (#43). #44's rg bullet was already
      shipped in v1.6.5; the filing dispatch ran the stale v1.6.2
      cache.
- [x] v1.7.5 (2026-12-01): the CI charter-bump gate (#41), the parked
      second half of the #32 consider-clause: `--charter-diff-base
      REF` requires a plugin.json version bump across agents/ content
      changes, `.charter-no-bump-ack` acknowledges wording-only edits
      (visible ok-lines, not silence), unreadable bases fail loudly,
      and CI wires the gate to the PR base sha (event.before, then
      HEAD~1) at full checkout depth; a bump is a strictly greater
      semver (the stale-PR cross-release case cannot pass), and
      fourteen fixture tests cover the acceptance rows including the
      loud failure paths. The README eval-seat count drifted to eleven
      in the same commit (release-auditor find).
- [x] v2.3.0 (2027-01-01): slop-reader lists the memories and figures that
      only the author can confirm.
- [x] v2.2.0 (2027-01-01): claw and shadow compare printed ISBNs with
      phase 1's own record, and keep unknown apart from none.
- [x] v2.1.0 (2027-01-01): the import seats compare stamps with what the
      books print, and check that corrections are applied.
- [x] v2.0.0 (2027-01-01): three seats and two skills removed (roster 38,
      skills 6); reasons under Declined.
- [x] v0.8.1 (2026-11-10): charter hardening before activation - claw's
      rung 0 becomes an explicit three-tool toolchain gate (REFUSED +
      install command on any miss), shadow carries the matching BLOCKED
      gate; library-side, the two skills name the delegation lane with
      their full bodies as the main-thread fallback.
- [x] v0.8.0 (2026-11-10): claw and shadow, the acquisition-pipeline
      seat (roster 26), drafted by charter-architect from Brandon's
      write-forward candidate and the split architecture agreed before
      dispatch. The founding read-only rule took its first recorded
      amendment, gated per the standing rules; a phase-3 write agent was
      scored and declined (ledger below); librarian's run-verb fence
      reworded in the same wave. Named for Wolfe's Shadow & Claw:
      shadow is the gate that watches, claw is the hand that executes.

## Dependencies that unlock existing agents (Brandon's moves, not waves)

- [ ] A hledger journal exists outside the encrypted-finance fence:
      ledger-analyst can return from tag v1.14.0.
- [ ] `~/.config/refs/portfolio.md` carries real positions: stock-broker
      gains portfolio-relative guidance.
- [ ] Statement exports exist as plain CSVs in a dispatch-named
      location: subscription-watchdog goes from not-applicable to
      live renewal audits.
- [x] The v0.3.0 + v0.4.0 + v0.5.0 activation pass (one reinstall
      covers all three). *(Completed 2026-10-05: install, relaunch,
      canaries all passing; pins were retained that time, only the new
      agents needed setting.)*
- [x] The v0.6.0 through v0.8.0 activation pass. *(Completed 2026-11-11:
      every seat through claw and shadow live and dispatching by the
      v0.9.0 wave; pins since re-verified 2026-11-20.)*

- [x] v1.10.0 (2026-12-19): deep-auditor, the deep audit tier (roster 41:
      twenty-seven read-only, thirteen write seats, one multimodal judge),
      drafted by charter-architect from Brandon's mission spec. The seat
      audits one repository at rest end to end, runs the documented
      workflows through their public entry points, and verifies findings
      by execution or code trace; its one write is dispatch-authorized
      issue filing (imprint-modeled external lane: dedupe, scratch-file
      bodies, read-backs, the rest of the issue surface untouched). Pinned
      GLM-5.4 as the audit tier; the 2026-11-23 deep-audit-seat decline is
      superseded for this candidate (ledger below) on the owner's motion
      plus two never-owned surfaces: execution-backed audit at rest (open
      issues #62/#63 the live friction) and the queue's write side. The
      v1.2.0 write-axis saturation verdict stays scoped as recorded (it
      bound that survey's slate). The release also lands the same day's
      debug wave (#62-#66): code-reviewer's substitutes and the uv-run
      bar, claim-verifier's prebuilt-binary reads and byte-exact pattern
      readers, issue-census's zero-match discipline and all-labels scan.

- [x] v1.10.1 (2026-12-20): the 2026-12-20 debug wave (roster unchanged):
      deep-auditor's VERIFIED-label discipline and Residue section (#67,
      #68) plus its fixture-reference filing rule (#70), issue-census's
      rung-0 body-length histogram (#70), claw's two-step lossy consent
      (#69), code-reviewer's GitClear tripwire rung (#74 item 4), and the
      web-doctrine line in the four web-research charters (#75). The same
      day's doc batches (#71-#74) shipped docs-only, no bump.
- [x] v1.11.0 (2026-12-27): the acquisition design-lane Wave 1 (#93,
      #94; roster unchanged at 41). The four pipeline seats adopt the
      versioned work-package/response contract (receipts stamped
      import-pipeline/1; claim classes verified/ambiguous/unverified;
      immutable prior receipts; resumable review; claw's read-only
      `run status` checkpoint lane with its contract floor; shadow's
      receipt-pair audit) and the source-content trust boundary, after
      the wave's gates landed the same day (CQ#379 v5.10.0, cquarry#304
      v3.4.0, cquarry#306 v3.1.0, cquarry#309 v2.25.0, vir-tui#58
      v2.8.1, CQ#402 v5.13.0 with #399 and #404). The synthetic
      JSON/markdown fixture core lands as
      scripts/gen_acquisition_fixtures.py; the EPUB/PDF battery stays
      gated on bindery-cli#318, and cquarry-plugins#129 /
      bindery-cli#313 consumption stays a recorded gated lane. Codex
      profiles propagate as codex-v0.3.11.

## v0.5+ candidates (each fires on its own green light)

- [ ] **ctf-recon**: research assistant over the local CTF stack
      (pwntools, checksec, radare2, Ghidra). Entry condition: a CTF
      season actually starts. The charter needs local-and-CTF-platform
      framing that stays inside the read-only line (analysis of given
      artifacts, never external targets).
- [ ] **log-miner**: journalctl and audit-log root-cause researcher for
      "what happened on this machine" questions. Entry condition: a real
      incident where manual journalctl grepping fumbled. The dispatch
      split from ci-triage must stay crisp (system state versus CI runs).

## Tooling and platform candidates (2026-12-17 cross-client audit harvest)

- [ ] **Machine-readable routing table for the ZCode edition** (the
      Codex `routes.toml` pattern): preferred models, requirements, and
      source-charter provenance per seat as repo data with a CI check.
      Why: ZCode's model pins live in client settings and global-file
      prose, both wipe-vulnerable on reinstall; a repo-checked table
      makes pin recovery and seat routing mechanically verifiable.
- [x] **Docs-roster parity gate** (2026-12-31, `scripts/check_docs.py`
      at the repo root, which also checks relative links): validate that prose roster listings
      (the ZCode global's name list, README fleet tables) cover
      `agents/*.md` exactly. The Codex CI proves declared-vs-documented
      gates work; content-level drift like the assay rubric mismatch is
      caught by nothing today because `source=` links check existence
      only.
- [ ] **Compact scored decision fixtures** (the Codex gates format: one
      question, fixed choices, mechanical scoring) as a cheap canary
      layer under the dispatch-level evals.
- [ ] **Consolidated main-chat apply checklist** for the thirteen write
      seats' propose modes (the `apply-workflows.md` pattern): one
      reviewed preflight and read-back checklist per seat so the main
      thread executes from procedure, not memory.
- [ ] **Charter-content equivalence check for cross-edition
      counterparts**: pin per-seat content hashes or pinned-rule
      sentences so a drift like the assay rubric mismatch cannot recur
      silently.

## Watch list (recorded, not committed)

- [ ] **First rule census (#171)**: due at the end of March 2027, together
      with the unused-seat review under Declined. The steps are in
      [AGENTS.md](AGENTS.md#rule-census-every-three-months).
- [ ] **dependency-auditor apply mode**: the v0.9.0 shape applied to
      manifest fixes (remove declared-but-unused, raise floors to the
      APIs actually used, sync toolchain pins; `cargo update -p` and
      `uv lock` are resolver runs, not builds). Fires on the next
      platform-bump wave (gtk4, rusqlite, Godot) whose fix list lands
      across three or more repos, or the first fumbled hand-apply.
- [ ] **kindle-sync**: EPUB export and rsync to the KOReader device
      over its KOReader-coupled sshfs mount. Fires when device syncs
      become a demonstrated routine (two import-to-device cycles
      inside one month); the mount's die-with-KOReader behavior makes
      an idle-watchdog agent the wrong tool for occasional syncs.

Filed 2026-12-25..26 as issues #93-#100 (the CalibreQuarry 5.x
design-lane wave): eight lanes, dependency-chained, gated on the
downstream artifacts each names. Wave 1 (#93, #94) shipped at v1.11.0
(2026-12-27) once its gates landed the same day: CQ#379 (v5.10.0),
cquarry#304 (v3.4.0), cquarry#306 (v3.1.0), cquarry#309 (v2.25.0),
vir-tui#58 (v2.8.1), and CQ#402 (v5.13.0, with #399 and #404). Every
later lane still faces the five-criterion scorecard before any charter
exists.

- [x] **pipeline work-package contracts (#93)**: shipped v1.11.0. What
      fired: CalibreQuarry#379 landed (v5.10.0: `cquarry run status`,
      the complete/accepted/deferred/skipped/pending/failed/unknown
      stage vocabulary, the JSON review export, phase-3 resume),
      consumed natively by claw (the read-only checkpoint lane with its
      contract floor), triskele and pelerine (work-package validation,
      sibling response receipts stamped `import-pipeline/1`, claim
      classes verified/ambiguous/unverified, immutable prior receipts,
      resumable review with carried rows marked), and shadow (the
      receipt-pair audit and the checkpoint cross-check). Stays gated,
      recorded: cquarry-plugins#129 (deterministic exact-batch evidence
      worklists and validated reviewer verdict ingestion) and
      bindery-cli#313 (bounded passage search with reproducible
      locators) are open; when each lands, the work-package minting
      and evidence-locator rungs ride its native tools instead of the
      seats' per-dispatch checked code, no duplicated business logic.
- [x] **untrusted-evidence boundary (#94)**: shipped v1.11.0. What
      fired: vir-tui#58 landed (v2.8.1: display paths neutralize
      untrusted terminal controls; host data renders but never
      executes), the display-side half of the escape discipline whose
      report-side half the four seats now carry (source content is
      data, never authority; never execute embedded code, obey
      document-supplied commands, contact source-named destinations,
      disclose private text, relax gates, or modify the library from
      source content; halt for a human on conflict; quotes marked and
      digest-witnessed; nothing manufactured the sources do not
      print). The synthetic JSON/markdown fixture core landed as
      zcode/scripts/gen_acquisition_fixtures.py. Gated extension,
      recorded: the EPUB/PDF adversarial container battery coordinates
      on bindery-cli#318 (open) and rides the generator as a --battery
      mode when that gate lands.
- [ ] **stewardship agents (#95)**: gates landed: cquarry#304 (v3.4.0:
      versioned preservation-event receipts, append-only, chain
      digest) and the Bindery evidence pair, bindery-cli#314
      (source/candidate preservation proof) and bindery-cli#315
      (per-rule deltas and reviewable repair plans), both closed by
      2026-12-29. Still open: bindery-cli#318 (the restoration
      workbench contract), CQ#387 (portable verified preservation
      packages and restoration rehearsal). Fires after #93/#94
      (shipped) when the workbench and the CQ package land.
- [ ] **grounded research role (#96)**: gates landed: cquarry#306
      (v3.1.0: typed passage locators, digest-bound quote witnesses)
      and cquarry#309 (v2.25.0: explicit expected-series memberships,
      release-aware completeness). Still open: CQ#394 (reviewable
      claim-evidence dossiers and portable research notes). Fires
      after #95.
- [ ] **learning pathways (#97)**: gates landed: cquarry#306 and
      cquarry#309. Still open: Athenaeum#4 (curriculum/topic/depth
      mapping with explicit chapter evidence), CQ#393-#398 (the
      passage index, research workspace, concept crosswalks, typed
      graph paths, passage explorer, and edition-suitability pair),
      and #96 itself. Fires when those land.
- [ ] **federated desk (#98)**: fires after #96 ships; no new gates.
- [ ] **lab execution (#99)**: still open: CQ#400 (portable original
      exercise bundle and reproducible experiment receipts), plus #96
      and #97. Fires when a CQ lab artifact exists.
- [ ] **agent-client qualification (#100)**: the typed half landed:
      CQ#402 (v5.13.0: typed operation descriptors, with #399 scoped
      reads and #404 plugin-manifest typed verbs). Still open: CQ#403
      (the optional local read-only stdio MCP adapter). Fires when the
      adapter contract lands, reusing #94-#99's boundaries.

## Declined (with reasons, so it stays decided)

- **Three seats and two skills, removed in v2.0.0** (2027-01-01, #135,
  #154). In 1,159 recorded seat runs since 2026-08-30, schedule-analyst
  had none, and ledger-analyst and fleet-sync-auditor had one each.
  - schedule-analyst: the calendar sign-in never worked, and Todoist has
    its own tools.
  - ledger-analyst: there is no journal to read. Bring it back when one
    exists.
  - fleet-sync-auditor: merged into workspace-sentinel, which already
    walked the same repos.
  - The herald skill: a second copy that had drifted from the standalone
    one.
  - The obsidian-headless skill: needs a paid subscription and was never
    used.
  repo-marketer, vault-archivist, music-archivist, and
  subscription-watchdog had no runs either and stay. Look at their use
  again at the end of March 2027.

- **A phase-3 write agent (raw WritableCalibreDB curation)**
  (2026-11-10): the write shape's human gate (audit, findings,
  Brandon's sign-off, bak, one transaction) sits between evidence and
  execution, so an agent either stops at findings (no win over
  shadow's pre-flight mode) or holds the pen unsupervised on the
  workspace's highest-blast-radius surface, with no seal or approved
  list to gate it. The library's own record decides it: agents are
  reliable on "contaminated" and unreliable on "fine" (21 overrides in
  49 on one wing), and five incidents of dropped or invented ids in
  agent record lists. The mechanical half ships as shadow's pre-flight
  and post-transaction modes; the judgment stays main-thread, and the
  phase-3 skill remains the judgment ledger. Unchanged by the v0.9.0
  amendment: it ruled judgment-heavy curation, not mechanically
  verifiable fixes, and librarian stays fenced.
- **Builders, language specialists, infra executors** (the bulk of
  community rosters): excluded by the read-only research charter, and the
  practitioner evidence says they duplicate what the main model already
  does well. (claw arrived v0.8.0 under tool-side structural gates, and
  v0.9.0 chartered five fence-gated audit-and-fix seats alongside it, a
  narrow deliberate slice. The bulk exclusion stands.)
- **Orchestrators and context-managers**: the no-nesting charter excludes
  them, and the one meta-agent kept by the practitioner filter carried
  the worst token-budget risk of his dozen.
- **perf-benchmarker**: meaningful benchmarking needs builds, which the
  charters forbid.
- **activity-analyst as its own agent**: folded into data-analyst's
  named-endpoint allowance rather than doubled.
- **docs-prose writer** (2026-11-11): judgment-shaped authorship, not an
  audit-determined fix. The v0.9.0 fence line chartered writes only where
  the audit determines the fix and its re-run verifies it, and drafted prose
  passes neither test (the phase-3 evidence class). The practitioner record
  already holds writer agents duplicating the main model, and release-notes
  prose has a single owner by design: the release skill writes it,
  doc-drift-auditor is fenced from it, release-auditor gates it. The lane
  that exists (main thread drafts, slop-reader grades) covers the need.
  Revisit only if commissioned drafting becomes a demonstrated recurring
  bottleneck.
  *(Superseded for the library-batch lane 2026-11-30, v1.7.0: the
  revisit condition fired, the 2026-11-24 wave's 12-slice drafting
  fleet over 264 books being the demonstrated recurring bottleneck,
  and the fresh-eyes 5.4b fact-check is the audit-shaped re-run
  verification the decline said drafted prose lacked; triskele's
  drafts mode carries the lane with pelerine gating it. The decline
  stands for repo-docs prose, whose single-owner lane is unchanged.)*
- **cascade-applier** (2026-11-11): declined under the standing bulk
  exclusion (builders/infra executors; v0.9.0 did not repeal it for code
  with behavior risk). Downstream call-site adaptation edits production
  code whose only real verification is a build, and builds are
  consent-gated for exactly their cost; the phase-3 reliability evidence
  (agents unreliable on judgment-heavy edits) is the same class. The
  existing lane covers it end to end: cascade-checker inventories, the main
  thread applies in worktrees, code-reviewer gates, CI verifies. Revisit
  only if mechanically pure cascade waves (pure renames) recur at scale.
- **workspace-sentinel apply mode (catalog reconciler)** (2026-11-11):
  the v0.9.0 fence model is inexpressible on the write target:
  `~/.gitrepos` is not a git repo and the dotfiles bare repo does not
  track the catalog (both verified live), so the clean-tree
  precondition and the diff/numstat re-verify legs have nothing to
  ride, and an unverifiable write to the workspace's ownership source
  of truth is what the fences exist to prevent. The rows are also
  judgment-shaped (descriptions, ownership marks). Reconciliation
  stays sentinel-finds, main-thread-edits.
- **Emulation and ML/AI experimentation seats** (2026-11-11): the gap
  survey's job-title failure mode: active interests with no named
  recurring job, no surface, and no recorded dispatch; a trigger would
  have nothing to fire on. Revisit when a concrete recurring job
  exists (a ROM-library hygiene pass, an experiment-tracking review),
  not before.
- **GitHub issues/notifications triage** (2026-11-11): solo
  push-based workflow with no issue volume to triage; imprint's lane
  deliberately excludes the surface. Revisit if the workflow ever
  moves to issue-driven.
  *(Superseded 2026-11-18, v1.4.0: the revisit condition fired. The
  workflow moved to issue-driven (the v1.3.0 debug-report duty files
  issues as a standing flow, CalibreQuarry's release log is
  issue-driven end to end, opends gates a release on open issues), and
  issue-census ships as the census-first answer: read-only, label-only
  verdicts never applied, never a comment or closure, on-demand only.
  The notifications half stays declined; the seat never watches.)*
- **A dedicated GLM-5.4 deep-audit seat** (2026-11-23): Z.ai's
  release-day flagship made an audit-native seat tempting (the official
  marathon-thinking admission reads as an audit trait, and the two-seat
  pin pilot landed the same day: claim-verifier and security-auditor on
  GLM-5.4). The existing audit seats already own every surface a
  consolidated forensic seat would claim (claim verification, security
  review, defect hunting, contract interpretation), so a new seat would
  duplicate the roster it serves; the write-axis saturation verdict
  stands. Revisit only if the pilot week shows the existing seats
  under-using 5.4's depth.
  *(Superseded 2026-12-19, v1.10.0: the owner brought a materially
  different candidate, not the consolidation seat this entry ruled.
  deep-auditor's two core surfaces were never among the owned ones
  enumerated above: execution-backed audit of a repo at rest (open issues
  #62 and #63 are the live friction of read-only seats improvising
  execution) and the issue queue's write side under explicit dispatch
  authorization. The duplication reasoning does not reach it; the seat
  ships GLM-5.4-pinned with the audit-tier write-lane policy amended
  narrowly for its one verb.)*

## Records kept here

- **Wave-selection evidence (2026-10-05).** Anthropic's multi-agent
  research write-up (90.2% research-eval gain for orchestrator-worker,
  roughly 15x chat token cost, explicitly a poor fit where subagents need
  shared context, "e.g. most coding"); Microsoft's guidance (go
  multi-agent only once single-agent limits are demonstrated); the
  practitioner who built 100 subagents and kept 12 (keepers are context
  wins; "defined by a job title, not a context win" never triggers;
  fuzzy overlapping descriptions made the orchestrator pick the wrong
  agent or none, so his filter cut them; he runs 3 daily); the VoltAgent
  awesome-list and the hesreallyhim
  directory (their additive roles over this roster are execution-shaped).
  Conclusion: the role axis is saturated at twenty-one; growth is
  domain-axis and scorecard-gated.
- **Dead or blocked surfaces, verified:** Stooq CSV endpoints
  (JavaScript proof-of-work wall), `www.sec.gov/files/*` (network block;
  use data.sec.gov plus efts), hledger `--lots` (does not exist in
  1.52.4), OSV's query API (POST; use `gh api /advisories` GETs),
  agent-shell system-mode `systemctl` (D-Bus connect times out,
  sandboxed and not; user mode works, system failed units ride one
  boot-scoped `journalctl -b --grep` pass), `borg info`/`list` in agent
  shells (passphrase-gated; use sys-maintain timestamps, cache mtimes,
  and repo state reads), gcalcli event queries (RefreshError
  invalid_grant on the stored session, 2026-11-11; `list` still
  answers from local cache), the HuggingFace per-repo model endpoint
  `api/models/<org>/<model>` (HTTP 401 keylessly and identical for a
  nonexistent repo, so absent and private are indistinguishable without
  auth; use the org listing `api/models?author=<org>` and the global
  `?search=` endpoint instead, both verified keyless-live 2026-11-23),
  the LoC SRU gateway `lx2.loc.gov:210` (times out from this network,
  curl exit 28 at 15s, verified 2026-11-30; chartered best-effort in
  the acquisition seats, OpenLibrary carries the catalogue rung).
- **Comparative-design report deltas (2026-11-18).** The 32-source
  comparative seat-design report's verdicts: 5 STEALs landed
  (code-reviewer fix-sketch and linter-folding, latro pinpoint
  citations, the untrusted-corpus lines on latro and issue-census, and
  the evals/ convention, v1.6.0); its 9 CONSIDERs and 11 SKIPs
  (including all of the release-automation lane, judged additive over
  release-auditor plus release-executor for a prose-first owner-gated
  flow) live in /tmp ephemera (comparative-designs-report.md and the
  campaign ledger, gone on reboot) and were never chartered from, so a
  future session re-reads rather than assumes them.
- **The usage-measurement gap:** ZCode session logs cannot measure
  dispatch counts (7-day retention, tool_use inputs not greppable), so
  roster-pruning calls ride judgment rather than telemetry. Revisit if
  the platform ever exposes dispatch counts.
