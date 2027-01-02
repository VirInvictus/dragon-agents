# Making slop-reader worth using

**Date:** 2027-01-01, all test runs on Opus 5.6.

**Questions:** can `slop-reader` catch text that hides its habits, stages a
person, or says nothing? And does it beat plain Claude well enough to be a seat
here?

**Answers:**

- It already caught staged and empty sentences. What it missed was believable
  invention: memories, people, and figures that read perfectly well. No reader can
  see those, so it now lists them for the author to confirm.
- Yes, by a modest margin. It finds the same problems as plain Claude and asks for
  about a third fewer unneeded corrections. The seat was added.

## What the research says

| Finding | Source |
| --- | --- |
| Models agree with human slop labels at about chance, and call far less text slop than people do | [Measuring AI "Slop" in Text](https://arxiv.org/abs/2509.19163) |
| Five frequent users of these models, voting by majority, misjudged 1 of 300 articles. A model given their notes did worse on humanized text and raised more false alarms | [Russell et al.](https://arxiv.org/abs/2501.15654) |
| In fiction, AI narrators explain the theme more often than human ones, 77% against 52% | [StoryScope](https://arxiv.org/abs/2604.03136) |
| Detectors flagged autistic writers more often, though under 2% of either group | [arXiv 2607.14729](https://arxiv.org/abs/2607.14729) |
| Professional editing moves detector scores. False positives ran from 0 to 100% across 13 detectors | [arXiv 2608.26710](https://arxiv.org/abs/2608.26710) |
| Perfect grammar, plain or formal prose, and mixed registers are not signs of AI. Heavy em dash use is now an older sign | [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) |

So the seat does not judge who wrote a text. It reports what a passage costs the
reader.

## Method

Every arm got the same request, with no tools. The first pass rule asked for
more defects found, and nothing met it: every arm already found nearly all of them.
The holdout used the rule from [2026-12-31](candidate-seats-2026-12-31.md) instead,
written down before its texts were fetched: find more, or find the same with fewer
false reports. A charter also had to raise clearly more invented claims.

- **Human text:** 18 excerpts published before ChatGPT, such as project
  documentation, essays, and RFCs. A false report is a text called not ready, or
  any finding marked `kill`.
- **Hidden defects:** sentences that say nothing, repeat the point, or voice a
  feeling about nothing. Opus wrote them to get past an editor, and each was
  slipped into a real paragraph.
- **AI text:** 20 pieces written to four levels of disguise, and five written as
  personal stories.
- **Holdout:** ten of the human texts, their 29 defects, and the five stories were
  made after the wording was frozen.

"Plain Claude" here had one extra sentence asking for the author's list, because
that sentence alone produces the list.

## Results

The holdout, with two runs per text and one per story:

| | Hidden defects | Runs with a false report | Corrections per human text | Invented claims raised |
| --- | ---: | ---: | ---: | ---: |
| ZCode charter, v2.2.0 | 58 of 58 | 6 of 20 | 2.05 | 11 of 74 |
| ZCode charter, new | 58 of 58 | 5 of 20 | 1.85 | 70 of 74 |
| Claude seat | 58 of 58 | 5 of 20 | 1.85 | 68 of 74 |
| Plain Claude | 57 of 58 | 8 of 20 | 2.70 | 72 of 74 |

- **Seat against plain Claude:** fewer corrections on 7 of 10 texts, more on none.
  The difference is 0.85 per text (95% interval 0.35 to 1.45).
- **New charter against old:** no real difference except the author's list.
- **`claude plugin eval`, three runs per case:** the seat passed every check. The
  built-in agent, without the extra sentence, found every defect but never asked
  about the memories. Both left the clean essay alone.

On the 20 disguised AI texts, every arm called at least 19 ready to publish.

## What did not work

- Sorting findings into four layers, with a category for each, found no more than
  the old charter did.
- Sending every exact figure to the author's list made the reader stop reporting
  figures that support nothing. The list now adds to the findings and never
  replaces one.

## Limits

- Only Claude was tested. The ZCode and Codex editions run on other models, and
  their own evals have not been run on this change.
- The human texts are well known and may be in the model's training data.
- Some false reports were fair. A few excerpts lost a paragraph when they were
  extracted, which left a question with no answer. Every arm saw the same text.
- The author's list also appears on honest text. It is a set of questions, and it
  can be long for a personal essay.
- A clean report does not mean that a person wrote the text, or that it is good.
