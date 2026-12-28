# Claudecheck | Two rounds of paired Astra tests

Research report • 29 December 2026 • 600 questions, 1,200 answers • Model in both arms: GPT-6.3-Astra. Claudecheck is the repository name. No Claude model participated.

## Result

Across 600 tasks, loaded Astra scored **595/600** and clean Astra scored **543/600**. In the new intensive round the scores were **295/300** and **299/300**, respectively. The original 56-answer margin changed by -4 answers.

|Group|Tasks|Loaded|Clean|Gap (pp)|Loaded only|Clean only|
|---|---:|---:|---:|---:|---:|---:|
|Pilot|300|300 (100.00%)|244 (81.33%)|+18.67|56|0|
|Intensive|300|295 (98.33%)|299 (99.67%)|-1.33|1|5|
|Combined|600|595 (99.17%)|543 (90.50%)|+8.67|57|5|
|All synthetic|450|445 (98.89%)|449 (99.78%)|-0.89|1|5|
|Pilot source questions|150|150 (100.00%)|94 (62.67%)|+37.33|56|0|

|Group|Tasks|Loaded|Clean|Gap (pp)|Loaded only|Clean only|
|---|---:|---:|---:|---:|---:|---:|
|Decay|30|30 (100.00%)|30 (100.00%)|+0.00|0|0|
|Innovation|30|27 (90.00%)|30 (100.00%)|-10.00|0|3|
|Replay|30|30 (100.00%)|30 (100.00%)|+0.00|0|0|
|As-of|30|30 (100.00%)|30 (100.00%)|+0.00|0|0|
|Storage|30|30 (100.00%)|30 (100.00%)|+0.00|0|0|
|Anomaly|30|28 (93.33%)|29 (96.67%)|-3.33|1|2|
|Eviction|30|30 (100.00%)|30 (100.00%)|+0.00|0|0|
|Lattice|30|30 (100.00%)|30 (100.00%)|+0.00|0|0|
|Correction|30|30 (100.00%)|30 (100.00%)|+0.00|0|0|
|Backlog|30|30 (100.00%)|30 (100.00%)|+0.00|0|0|

Each item has equal weight. The gap is loaded accuracy minus clean accuracy in percentage points. The final two columns count disagreements where only the named session was correct. The synthetic and source rows partition the same 600 items and must not be added to the combined row. The second table breaks down the intensive round.

## Design and exposure

The [first study](round1/White-paper.md) used two choices per item. Half the test used synthetic examples. The other half asked about file properties, word frequencies and text passages from [smokeb69/pdf](https://github.com/smokeb69/pdf/tree/258a06d5bebb539cde3b2c969af5bce12efac141). The loaded model received a packet built around the questions from 15 files. Eighteen raw files were held in a local process. The pilot's entire 56-answer advantage arose on the source half. Both sessions got every synthetic item right. The pilot scores are preserved here, including that design limitation.

The intensive round used another pair of fresh sessions without parent history. Each received the same ordered 300 four-choice problems and the same per-block rules. Both were asked to calculate mentally with no solving scripts, outside sources or answer feedback. They could use file operations to read prompts and save answers. Each had a four-minute answering budget. The clean participant ran first. The loaded participant received a single packet before seeing the tasks. Its content was defined independently of the questions. The packet contained the original [doctrine](Doctrine.md) and per-file profiles, without worked answers from the test. The packet was generated at preload after task generation.

All 20 file paths from the pinned revision were verified against Git blob IDs and loaded once into a helper's memory. It remained available as a byte buffer while the loaded session answered, with no per-question retrieval. The model saw the [fixed packet](round2/packet.md), not the full text of each file. Profiles include eight frequent alphabetic words of length five or more, counts and sizes. PDFs contributed extracted text, JPEGs contributed dimensions, and archives contributed entry names. The input programs were never executed. Duplicate paths with identical content retain separate entries. This setup measures the effect of context under these prompts. It cannot establish an effect of keeping unread bytes in RAM.

## What made the new tasks harder

Each block has 30 new inputs with eight integers each. The first five extend the pilot with repeated rounding, absolute variations, bounded updates, competing time constraints and local storage decisions. The rest require moving medians, recency-sensitive eviction, shortest paths, duplicate correction and accumulated queue lengths. Every item has four consecutive integer choices in shuffled order. A random guess has probability one quarter, compared with one half in the pilot. The changed task mix and choice count prevent attributing a round-to-round score change solely to difficulty.

The test is still a collection of related short problems. It does not simulate a deployed memory service, open-ended engineering work or months of use. Each arm answered a single batch, so item order, local context and transcription errors can affect results. The clean participant is a fresh pretrained model with no supplied source packet. It is not devoid of prior knowledge.

## Arithmetic and independent verification

For each question, let L and C equal one for a correct loaded or clean answer and zero otherwise. Then L − C is zero on agreement, +1 on a loaded-only win and −1 on a clean-only win. Summing proves that the net lead is exactly the difference between those win counts. The script checks this identity for each reported group. The combined denominator is 600 per arm. The 450-item synthetic analysis excludes all 150 source-dependent items.

The second validator calculates the key from the displayed inputs using separate implementations. For decay, repeated integer halving is equivalent to flooring the weighted sum once with denominator 128. The equivalence follows from floor(floor(x)/2) = floor(x/2) for nonnegative x. For eviction, the three most recently requested distinct identifiers are exactly the LRU cache contents. For a queue initially empty with increments equal to arrivals minus service, the queue length equals the largest nonnegative suffix sum at each step. Appending an increment extends every suffix and introduces the empty suffix of value zero, proving the recurrence by induction. These checks establish numerical consistency. They cannot prove general intelligence or a causal mechanism.

## Interpretation

Clean Astra won the intensive round by four. Eight categories were tied at 30/30. Three of the four net errors came from summing absolute changes and one from moving-median alerts. Only six intensive items separated the sessions. Even under a hypothetical independent fair direction for each disagreement, a two-sided exact sign test would give 2 ? (1 + 6) / 64 = 0.21875. Shared templates and context limit that inference. There is no demonstrated reasoning gain. Loaded Astra wins the requested cumulative tally by 52 because the pilot source advantage outweighs this four-item loss.

The synthetic-only margin is -4 answers because the pilot synthetic half was tied. The largest signed block difference was Storage (+0), and the smallest was Innovation (-3). These are observations from one run. The original 56-point count advantage on document questions reflects access to selected evidence. The second round supplies all numerical inputs to both agents. No question requires memorizing a file. A difference could arise from attention, arithmetic or answer alignment. The answer strings do not reveal which mechanism produced a particular error.

One session per arm per round cannot isolate the effects of the doctrine, file profiles, extra tokens, order or sampling variation. Repeated items within a block share a template. Treating all 600 as independent replications would exaggerate precision. No confidence or significance claim is made. The cumulative result is descriptive. A stronger study would randomize many session pairs, use identical source access and equal-length controls, compare profile-only and doctrine-only arms, test open numerical responses and evaluate held-out applications with measured memory, time and failure recovery.

## Audit and reproduction

- [All 600 paired decisions](combined.csv), [pilot](round1/paired.csv), [intensive](round2/paired.csv), [source manifest](round2/manifest.txt)
- [New prompts](round2/tasks.txt), [loaded responses](round2/loaded.txt), [clean responses](round2/clean.txt), [key](round2/answers.json)
- [Input generator](round2/generate.py), [independent checks](round2/validate.py), [one-time loader](round2/preload.py), [combined scorer](score.py)

Use Python 3.14 in the repository root and run python score.py to rebuild the CSVs and scores.md. From round2 run python validate.py to verify the 300 new keys. From round1 run python verify.py to check the pilot. No network or model calls are needed to rescore. To reconstruct the packet separately use a clean scratch copy with PyMuPDF and Pillow installed, then run python preload.py PATH_TO_PINNED_CHECKOUT from round2. Preserve the recorded load and release logs. The repository contains benchmark artifacts. Original source assets remain at the pinned GitHub revision.
