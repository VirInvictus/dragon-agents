# evals/

The standing eval convention (v1.6.0): one directory per seat, holding
a realistic dispatch prompt and the output-shape assertions a grader
checks the dispatch's final message against.

- `evals/<seat>/prompt.md`: the dispatch prompt, exactly as a
  dispatcher would send it, self-contained (paths, scope, standing,
  the no-subagents line).
- `evals/<seat>/graders.md`: what the output must contain for the
  dispatch to pass, derived from that charter's Output section: fixed
  table columns, verdict vocabularies, refusal lines, and the fences
  the charter forbids crossing (a grader that watches for the fence
  being crossed is part of the eval).

- `evals/<seat>/fixture.sh`: builds the input, with no network and no
  real data. It writes to `/tmp/dragon-evals/<seat>`, the folder the
  prompt names, and refuses one that is not empty. Pass another folder
  as its argument to inspect it there. Shared setup is in `lib.sh`.
  Git commits use fixed dates, so every build is the same.

Run the fixture before the dispatch:

```sh
bash zcode/evals/release-auditor/fixture.sh
```

A prompt does not say what was planted; the graders do. An eval that
reads a real repo or vault has no fixture. Its prompt says `Live
target:`, and its answers change over time.

Seeding is incremental: an absent evals/ directory or a seat without
an entry passes validation. `python3 scripts/validate.py` parse-checks
whatever exists (a seeded seat must name a charter on the current
roster and carry nonempty prompt.md and graders.md; the failing path
is named). Grading
itself is a dispatch-time act: run the prompt against the seat, then
check the final message against graders.md, before charter-changing
releases for the seats whose charters moved, and as the canary when a
seat lands.

The prompts here double as the activation canary ladder: a fresh
conversation, one dispatch per seat, the grader checklist as the
acceptance bar.
