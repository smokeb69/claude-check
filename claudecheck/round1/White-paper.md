# SIGIL / Astra | A paired test of source access and transfer

29 December 2026 • Timed exploratory study • Repository [smokeb69/pdf](https://github.com/smokeb69/pdf/tree/258a06d5bebb539cde3b2c969af5bce12efac141)

## Research question

Does giving one fresh GPT-6.3-Astra session a single evidence packet improve its forced-choice accuracy over another fresh GPT-6.3-Astra session? Is any advantage present on new numerical problems as well as questions directly answered by the packet?

## Method

The unit of comparison is the same question answered once by each session. Each received all 300 items in order, ten blocks of 30. No feedback, answer key, executable repository content or internet research was allowed during answering. Both sessions could guess. Forced choice makes the uniform random expectation 150/300. A clean session still has pretrained knowledge and sees all questions together. Neither session inherited the parent conversation.

The first 150 items test weighted temporal sums, signed innovations, exact delta replay, effective versus arrival time and storage break-even. These use seeded synthetic inputs, independent of the source documents. The last 150 compare file sizes, filtered token counts, frequent words, source attribution and token continuation. F identifiers are deliberately opaque to the control. The source half therefore measures a strong informational advantage by design. Averaging both halves equally is a scoring choice.

The test generator froze questions from the 15 files available at generation. The evidence packet includes their names, sizes, extracted statistics and 60 shuffled passages selected to contain the tested phrases. This is an open-book upper-bound test. Passage selection is informed by the questions. It cannot test autonomous search or unaided long-term retention. Word counts use ASCII alphabetic runs of five or more characters, lowercased. PDF text came from PyMuPDF, ZIPs contributed names only, images contributed dimensions and bytes only. No OCR, archive execution or adoption of instructions from the corpus. The two identical screenshot paths count as distinct entries.

## Findings

**Overall, loaded versus clean.** 300/300 (100.0%) versus 244/300 (81.3%). The loaded session's net difference was +56 answers. Of that difference, +56 came from corpus questions and +0 from transfer questions.

**Transfer.** 150/150 (100.0%) versus 150/150 (100.0%). **Corpus.** 150/150 (100.0%) versus 94/150 (62.7%). These are accuracy scores for this particular pair of sessions. All 300 answer keys were cross-checked against separate calculations or the frozen packet before scoring.

**Coverage limitation.** The one-time helper held 18/20 Git-verified files (32,727,275 bytes) locally during the loaded run. The missing files at preload were somnus_v2.zip and THE_ULTIMATE_REFINED_CONSCIOUSNESS_ACTIVATION.md.pdf. The model received one 15-file evidence packet. Three additional resident files contributed no questions or visible excerpts. The helper held bytes separately and did not compute answers. This is a partial-corpus pilot, not the requested full-corpus benchmark. The clean session reported guessing on the source half.

|Block|N|Loaded|Clean|Gain pp|Loaded only|Clean only|
|---|---:|---:|---:|---:|---:|---:|
|Temporal filter|30|30|30|+0.0|0|0|
|Residual|30|30|30|+0.0|0|0|
|Replay|30|30|30|+0.0|0|0|
|As-of recall|30|30|30|+0.0|0|0|
|Storage|30|30|30|+0.0|0|0|
|File size|30|30|14|+53.3|16|0|
|Lexical volume|30|30|22|+26.7|8|0|
|Frequency|30|30|15|+50.0|15|0|
|Attribution|30|30|24|+20.0|6|0|
|Sequence|30|30|19|+36.7|11|0|
|Transfer|150|150|150|+0.0|0|0|
|Corpus|150|150|94|+37.3|56|0|
|Total|300|300|244|+18.7|56|0|

## What the numbers establish

For item i let L and C be binary correctness indicators. If both are right or both wrong the difference is zero. Otherwise the difference is +1 or −1. Consequently the exact percentage-point difference is 100 times (loaded-only wins minus clean-only wins) divided by N. The scorer verifies this identity for every row. This is a finite-sample arithmetic proof. It does not prove a universal performance advantage.

The synthetic keys follow from direct identities. A prediction plus (observation minus prediction) equals the observation. Replay of deltas telescopes to the final state. For a query at effective time 4 the event effective at 5 is ineligible, and the event at 3 is eligible only once received. For n records of literal cost a and reference cost b with shared cost d, templates win exactly when d < n(a−b). Each item has two choices and no tie. These identities justify the scoring rules without assuming any theory of cognition.

## Interpretation and boundaries

The largest difference was on file size (16 additional correct), followed by word frequency (15), sequence (11), lexical volume (8) and attribution (6). These five differences sum to 56. There were 244 joint successes, 56 loaded-only successes, zero clean-only successes and zero joint errors. The overall gain is 56 divided by 300, or 18.67 percentage points. The corpus gain is twice that because the other half contributed zero. Near-identical questions and repeated file IDs can leak clues across the batch. The clean session's 94/150 on corpus items is above the random expectation of 75 and should not be equated with independent coin flips.

Both sessions hit the transfer ceiling. Even a much stronger reasoner could not exceed 150 correct. A harder follow-up would use multistep streams with late corrections, missing observations, novel schemas and plausible near-ties, asking for exact values without answer choices. The current results do not discriminate between equal ability and insufficient task difficulty.

A file identifier by itself does not reveal a byte count. Giving the mapping to one session changes what is knowable. Excerpts also turn continuation into a lookup. In contrast, both sessions receive all inputs needed for the arithmetic. A gain on document items cannot establish improved reasoning. A difference on transfer could reflect stochastic variation, order, fatigue, context length or answer alignment. No timing or RAM comparison follows from correctness.

There is one session per condition. Many items share templates, sources and a single context. Treating 300 answers as 300 independent model replications would overstate precision. No population significance claim is made. Neither a production SIGIL implementation nor a compression engine was tested. No claims about consciousness, model weight changes, exact archive recovery, latency, anomaly detection, permissions or production readiness follow.

## Stronger follow-up

Repeat with randomized session pairs and counterbalanced order. Compare clean, full raw retrieval, an equal-length neutral packet and SIGIL state with identical source access. Build the state before seeing the questions. Hold out documents and use blinded human-reviewed semantic answers. Test delayed recall and corrections across turns. Measure peak private bytes, storage including residuals, latency, recovery after restart and false alerts separately. Summarize uncertainty across independent session pairs. Require a transfer gain over ordinary retrieval before crediting recursive memory.

## Audit trail

paired.csv contains every question, answer, key and correctness flag. pilot.py defines the generator with seed 12901. evidence.txt fixes the packet and F identifiers. resident.py records the raw-file inventory and implements the one-load buffer. score.py recomputes the paired table from the two response files and key.json. Recreating questions requires exactly the 15 files listed in evidence.txt in an isolated data directory. The frozen questions take precedence over regeneration.
