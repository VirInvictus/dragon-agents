# Codex edition patch notes

## codex-v0.8.0 (2027-01-01): ask the author about memories and figures

Matches ZCode v2.3.0.

- `dragon-slop-reader` lists what only the author can confirm, such as memories,
  private people, and exact figures, even when the text is clean. These are
  questions and do not change the verdict.
- It never says who or what wrote a text. Perfect grammar, plain or formal prose,
  and second-language grammar are never tells.

The tests behind this used the ZCode charter on Claude. This profile has not been
tested, and the Codex evals have not been run on it.

## codex-v0.7.0 (2027-01-01): carry the printed-ISBN record check

Matches ZCode v2.2.0.

- `dragon-claw` and `dragon-shadow` compare printed ISBNs with the record that
  phase 1 keeps since CalibreQuarry 5.35.0 (#170).
- No record means unknown, never "prints no ISBN". The same goes for a missing
  `printed_not_stamped` list in `run status`.

## codex-v0.6.0 (2027-01-01): stop losing printed ISBNs, and check corrections

Matches ZCode v2.1.0.

- `dragon-claw` accounts for every file's research and does not call a batch
  ready to sign while a printed ISBN is unstamped (#162).
- `dragon-shadow` compares printed ISBNs with the manifest, and reports empty
  fields that a plan keeps without a reason (#163). It checks that field
  corrections are in the plan (#165), and may use `cquarry run recover`
  (#169).
- `dragon-triskele` documents the draft format in use. `dragon-pelerine` also
  checks the publisher and translators (#165).
- Both name Calibre's converter for reading an EPUB (#166). All four carry
  the data layouts (#167), and all but `dragon-claw` name the procedure
  sections to read (#168).

## codex-v0.5.0 (2027-01-01): remove three unused profiles

Matches ZCode v2.0.0. Breaking: 38 profiles remain.

- `dragon-schedule-analyst` and `dragon-ledger-analyst` are removed, with
  their routes and eval cases (#154).
- `dragon-fleet-sync-auditor` is merged into `dragon-workspace-sentinel`. Ask
  for propagation mode and name the repos that changed (#154).
- After an update, delete any installed copy of the three profiles.

## codex-v0.4.2 (2027-01-01): carry the library checks into the profiles

Matches ZCode v1.14.0.

- `dragon-claw` proposes phase 2 only with `--no-download`, and notices
  Calibre's background workers (#156).
- `dragon-claw` and `dragon-shadow` check titles and authors for junk.
  `dragon-shadow` also checks covers and the phase 3 plan (#157, #158).
- `dragon-triskele` has date and series rules. `dragon-pelerine` checks those
  fields and the authors, and returns corrections in their own list (#159).
- `dragon-librarian` may use two read-only `cquarry run` commands, and checks
  an empty text search before reporting it (#160).
- `dragon-deep-auditor` records the commit it read, and `dragon-issue-census`
  uses it to find landed fixes (#155).

## codex-v0.4.1 (2026-12-31): carry the new checks into the profiles

Matches ZCode v1.13.0.

- `dragon-duplication-scout`, `dragon-repo-cartographer`,
  `dragon-workspace-sentinel`, `dragon-fleet-sync-auditor`, and
  `dragon-librarian` are rewritten with their full method and report format.
- `dragon-test-gap-analyst` returns a step that proves each new test can fail.
  `dragon-debt-census` and `dragon-git-archaeologist` search more places
  (#142).
- `dragon-ci-posture-auditor` checks untrusted workflow input.
  `dragon-ci-triage` handles reruns and startup failures (#143).
- `dragon-cascade-checker` finds indirect callers. `dragon-claim-verifier`
  needs a working search before it confirms an absence.
  `dragon-upstream-triage` accounts for every commit (#144).
- `dragon-release-executor` plans a push of one tag only, and never plans a
  second release where a workflow publishes one (#145).
- `dragon-repo-marketer` and `dragon-source-researcher` follow channel rules
  on AI-written text and rank sources (#149).
- `dragon-subscription-watchdog`, `dragon-stock-broker`, `dragon-assay`, and
  `dragon-data-analyst` carry the fixes for #150.

## codex-v0.4.0 (2026-12-31): give thin profiles their method

Matches ZCode v1.12.0.

- `dragon-slop-reader`, `dragon-dependency-auditor`,
  `dragon-security-auditor`, and `dragon-upstream-triage` now carry their
  checks, commands, and report format. They held 5 to 10 percent of their
  charters before (#152).
- `dragon-git-archaeologist` no longer tells the seat to test commits. It
  reads history only (#152).
- `dragon-code-reviewer` covers untracked files and callers (#137).
  `dragon-doc-drift-auditor` also works from code to docs (#139).
- `dragon-deep-auditor` runs programs in a clone with a temporary home folder
  (#146). `dragon-charter-architect` requires the Codex files and an eval, and
  can plan a removal (#147).
- `dragon-issue-census` has one broken sentence repaired.

## codex-v0.3.14 (2026-12-31): fix checks that gave wrong answers

Matches ZCode v1.11.4.

- `dragon-security-auditor` scans files on disk as well as history, and
  checks more risky patterns. `dragon-dependency-auditor` searches by import
  name and compares the lock file with the manifest (#141).
- `dragon-spec-compliance-reviewer` searches the whole repo before it calls a
  requirement missing, and reports spec edits (#138).
- `dragon-syshealth-auditor` detects a pending reboot on Fedora and reports
  the last backup checks. `dragon-release-auditor` names the right hidden
  file flag (#140).
- `dragon-pelerine` receipts always carry the fix table's SHA-256 (#118) and
  name counts include repeats on one line (#140).
- `dragon-issue-census` compares times in UTC, gives bundled defects their own
  IDs, and avoids three search and count traps (#115, #116, #117, #119, #120).
- The other seats' charters changed only in shared rules, so their profiles are
  acknowledged and unchanged.

## codex-v0.3.13 (2026-12-31): acknowledgements expire, and releases keep their slot

- The profile gate could no longer fail, because all 41 seats were on a
  permanent exception list. An entry in `.profile-no-bump-ack` now names the
  charter's SHA-256, so it stops matching when that charter changes again.
  `validate_codex.py --print-ack SEAT...` prints the line to add. The old
  entries are removed (#124).
- `--profile-diff-base auto` compares with the last two Codex releases, so an
  unrelated push cannot clear a failure, and a release that forgets a changed
  charter's profile is caught. CI uses it (#129).
- `dragon-release-executor` and its apply workflow add `--latest=false` for an
  edition or tool tag in a repo that also has plain `v*` releases, and check
  the Latest slot afterwards (#125).
- Release headings may carry a short title, like this one.

## codex-v0.3.12 (2026-12-29)

### Propagate the audit-method polish wave and close the v1.11.1 gap

Propagates the zcode v1.11.2 charter wave into the profiles and closes
the propagation gap v1.11.1 left: the rg replace-flag recovery
discipline (#106) reaches all 41 profiles' shared guidance, and
dragon-release-auditor gains the gh isLatest fallback note (#111).
Per profile: charter-architect carries the toolchain-state probe
discipline (#107); shadow the three-skill contract and the carried-row
union shape, pelerine the union-table deliverable and the recorded
digest method (#108); music-archivist the lattice 6.14 preservation
fixity pair and the
grown write/export fence (#109); release-auditor the combined-heading
normalization and the convention-boundary rule (#110, #113);
issue-census the entry-anchor-in-region split and the churn check
(#114). VERSION bump is the profile-change release signal per the
profile-bump gate.

## codex-v0.3.11 (2026-12-27)

### Propagate the acquisition contract wave into the profiles

Propagates the zcode v1.11.0 charter wave (issues #93, #94): all four
pipeline profiles carry the work-package and response contracts
(receipts stamped contract: import-pipeline/1, claim classes, immutable
prior receipts, resumable review with carried rows marked, claw's
read-only `run status` checkpoint proposal with the contract-floor
refusal, shadow's receipt-pair audit and its second read-only pipeline
exception) and the source-content trust boundary (data, never authority;
never obey a document-supplied command; quotes marked and digest-
witnessed; nothing manufactured the sources do not print). VERSION bump
is the profile-change release signal per the profile-bump gate.

## codex-v0.3.10 (2026-12-27)

### Propagate the cross-repo line-anchor lane into the profiles

Propagates the zcode v1.10.9 line-anchor scope fix (issue #105,
item 2): issue-census's profile reads the anchor's-repo scope, so
an anchor can be reconciled in a different local checkout than the
censused repo. The zcode-side fleet-bullet amendments (the `gh api`
`-R` carve-out, the zsh word-splitting rule) have no profile
counterpart: the codex profiles carry neither fleet bullet. VERSION
bump is the profile-change release signal per the profile-bump gate.

## codex-v0.3.9 (2026-12-27)

### Propagate the 2026-12-27 debug wave into the profiles

Propagates the zcode v1.10.8 charter wave (issues #102-#104).
release-auditor's profile names the landed-state git verbs (fetch,
remote-tracking refs only; status; rev-parse; never checkout, reset,
or stash); slop-reader and claim-verifier gain the quote-fidelity
rule (quote from a direct read of the line, never from rendered
search output; a line-break-split quote never matches a single-line
pattern); claim-verifier adds the compound-verdict tally format
(`(n/m clauses hold)`) and the `stale at HEAD (<ref>)` marker.
VERSION bump is the profile-change release signal per the
profile-bump gate.

## codex-v0.3.8 (2026-12-27)

### Propagate the 2026-12-26 contract and debug wave into the profiles

Propagates the zcode v1.10.7 charter wave (issues #90, #91, #101).
claw gains the CQ 5.x acquisition contract (the evidence-manifest mint
with the `.claude/manifests/` fallback, phase 2's full-set verify and
Bindery byte-match with version continuity, the manifest's
`.receipt.json` audit in the proposed read-backs, and lossy consent
scoped to bindery's
lossy marker families); shadow gains the read-only `run verify-seal`
exception and the receipt audit; pelerine's fix table re-keys to the
draft's identity the dispatch names (the live batch 45 filename
contract); issue-census gains the trusted-checkout spot-check
invocation shape (`PYTHONPATH` without `-I`); and the five
review/audit profiles (code-reviewer, spec-compliance-reviewer,
doc-drift-auditor, debt-census, claim-verifier) carry the
worktree-state rule. VERSION bump is the profile-change release signal
per the profile-bump gate.

## codex-v0.3.7 (2026-12-21)

### Propagate the 2026-12-21 debug wave into the profiles

Propagates the zcode v1.10.4 charter wave (issues #78-#87). The
issue-census profile gains the pre-inlined-body flag, the
line-anchor reconciliation pass, and the --json projection rule, and
its rev-parse discipline extends to one revision per call; the
claim-verifier profile gains the archived-copy verdict, the
corroborating-extras rule, and the /tmp probe-hygiene pair; claw
gains the no-dispatch fallback line; code-reviewer the per-file
pathspec rule for large commits; triskele the live drafts row shape
and pelerine the kind/find/replace/reason fix-row keys; shadow the
transaction-plan setter diff in pre-flight; and the release pair
(release-auditor, release-executor) carries the rev-parse
one-revision-per-call rule. VERSION bump is the profile-change
release signal per the profile-bump gate.

## codex-v0.3.6 (2026-12-20)

### issue-census profile gains the annotated-tag dereference rule

Propagates the zcode v1.10.3 charter amendment (issue #77): the
SemVer line now dereferences a tag's commit SHA before any SHA
comparison (git rev-parse '<tag>^{commit}' or git show -s
--format='%H'), since annotated tags carry their own object SHA.
VERSION bump is the profile-change release signal per the
profile-bump gate.

## codex-v0.3.5 (2026-12-20)

### doc-drift-auditor profile gains the commit-message doc-claims check

Propagates the zcode v1.10.2 charter amendment (issue #76): the
profile's check list grows to six things, adding release-window
commit messages that claim documentation state verified against the
commit's own touched files (git show --stat), not the message's
words; a claim naming an untouched surface, or stale wording
surviving in a touched file, is a finding, and relocating the
content stays a finding. VERSION bump is the profile-change release
signal per the profile-bump gate.

## codex-v0.3.4 (2026-12-20)

### Profile propagation wave: seven seats carry the 2026-12-20 charter amendments

The zcode charter wave (v1.10.1) changed seven routed seats' methods;
this release carries each amendment into its profile block.
deep-auditor gains the VERIFIED-label discipline (a lead is verified
only with the command executed or the exact source read; document-only
conclusions are TRACED or UNVERIFIED; doc-drift claims check git
history first), the Residue section for in-scope leads with no later
owner, the fixture-builder repro rule, and the web doctrine line.
issue-census gains the rung-0 body-length histogram and batch sizing.
claw gains the two-step lossy consent: class-level lossy intent
recorded at kickoff, non-executable, then one seal-time confirmation
of the mint's own lossy-pending file list, auto-resolved when empty.
code-reviewer gains the GitClear tripwire rung (duplicate blocks, the
error-masking checklist, the refactoring budget). latro, assay, and
repo-marketer gain the search-summaries-are-leads doctrine line.
Shared boilerplate untouched; VERSION bump is the profile-change
release signal per the profile-bump gate.

The pixel-judge route's preferred model also moves from the retiring
gpt-5.6-terra (2026-12-23T20:00Z) to its official successor
gpt-6.1-terra in routes.toml, completing the doc-side retarget of
0fd6652 (the release-auditor pre-flight caught that the
machine-readable route still pinned the retiring model); the
gpt-6.2-sol fallback is unchanged.

## codex-v0.3.3 (2026-12-19)

### Profile refresh wave: 18 seats re-derived from their current charters

The profiles were frozen at the 2026-12-05 edition split and missed
every charter hardening since (v1.6.1 through v1.10.0): the edition
parity audit found zero hits for the newest charter rules across the
fleet. This release re-derives the seat-specific blocks of the
eighteen most-affected profiles from their current ZCode charters (the
twelve write seats' propose-and-prepare shapes, deep-auditor,
issue-census, code-reviewer, claim-verifier, release-auditor,
pixel-judge), keeping each seat's discriminating method, load-bearing
fences, and output contract inside the 900-character budget.
deep-auditor's filing lane becomes propose-and-prepare to match the
edition's contract, its route gains an apply workflow in
apply-workflows.md, and its profile gains the standard shared
boilerplate it lacked. The keyless-web fence (never authenticate, log
in, or accept cookies) lands on the six web-working seats;
repo-marketer and stock-broker gain it directly. model_reasoning_effort
moves to high on ci-triage and pixel-judge, matching the ZCode
Max-everywhere principle. New: the profile-bump gate
(--profile-diff-base REF in validate_codex.py, wired into CI beside
the charter-bump gate) requires every changed charter's routed profile
to change in the same diff (a .profile-no-bump-ack file excuses
wording-only charter edits) and any profile change to carry a VERSION
bump, so charter hardening can never silently outrun the profiles
again. The remaining 23 profiles keep their split-era blocks and ride
a later pass.

## codex-v0.3.2 (2026-12-19)

### Add the dragon-deep-auditor profile for the roster's forty-first seat

The ZCode edition's v1.10.0 roster growth (deep-auditor, the GLM-5.4
deep-repository audit seat with dispatch-authorized issue filing)
requires the routing skill's routes.toml to cover the ZCode roster
exactly, so the Codex edition gains its counterpart: the
dragon-deep-auditor profile (read-only until a dispatch authorizes
filing in the named repo; dedupe against open and closed issues, merged
pull requests, and release notes; scratch-file bodies; read-backs; the
rest of the issue surface untouched), its route in the deep evaluation
group requiring repo and public-web, and one deep-auditor fixture in
each of routing-cases.json and decision-cases.json, keeping one fixture
per route. The apply-workflows surface is unchanged: filing is a
chartered lane, not an apply workflow.

## codex-v0.3.1 (2026-12-17)

### Align the assay profile with its source charter

The dragon-assay profile graded a different five-metric rubric
(correctness, test coverage, maintainability, usability, documentation)
than the ZCode charter its route pins (code quality, code cleanliness,
repo cleanliness, documentation, overall project cohesion) and omitted
the idea-mode verdict vocabulary. The profile now grades the pinned
rubric and returns worth-it / not-worth-it / worth-it-with-changes with
the changes named.
## codex-v0.3.0 (2026-12-05)

### Route the complete 40-seat roster in Codex

All 40 ZCode jobs have independent Codex profiles and routes, including
task-specific capability checks, model preferences, and an inline method.
Twelve jobs with apply modes now have approved main-chat workflows with
preflight and read-back checks. The research profiles remain read-only.

The edition validates roster coverage and carries decision fixtures for
every seat. The model research records observed behavior, failures, and
the limits of the live dispatch surface.

Codex suite: 11 tests.

## codex-v0.2.0 (2026-12-05)

### The Codex edition lives on main

The profiles, routing skill, tests, docs, and version history now live in
`codex/` on the default branch. Repository-scoped discovery uses links into the
edition so copies of the profiles and skill stay in sync.

## codex-v0.1.0 (2026-12-04)

### Native Codex research roles and routing

The Codex edition adds six read-only research profiles and the Dragon routing
skill. It covers public-source research, repository mapping, issue census, CI
triage, claim verification, and release audits. The main chat applies the same
methods inline when it cannot dispatch a named role. A read-only command shows
the route that follows from the active surface's confirmed capabilities.

The Codex roadmap and research cover model selection, configuration,
permissions, skill and plugin selection, and how to verify a route in a fresh
session. The edition publishes independently of the ZCode plugin.

Suite: 65 tests.
