# SIGIL | Recursive memory for changing systems
## Doctrine, technical white paper and delivery plan

Design review draft 1.0 • 29 December 2026 • Source image: H:\sigil_system.png

**Decision requested.** Approve or revise a specification for a read-only memory layer. No software, integrations, live data collection or automatic actions are part of this document. All numbers below are worked examples or proposed acceptance criteria. There are no measured performance results.

## 1. Thesis and scope

A system can remember a recurring pattern once, record what differs at each occurrence, and retain the evidence needed to explain or reconstruct each observation. It can also maintain a small working memory of recent changes at several timescales. These are separate capabilities. A compact working state can answer “what changed?” even when the evidence archive still grows.

The common interface is an observation of an entity, at a time, from a source. Entities may be devices, documents, services, projects, accounts or groups. A domain supplies identity, measurement units, meaningful events, normal operating regimes and allowed uses. For a system without reliable observations, the mirror must report missing coverage. It cannot infer an unobserved history uniquely.

The intended questions are:

1. What did we observe, and what did we know at a particular time?
2. What repeats, what changed, and which other observations are related?
3. Can we reproduce the original evidence? Which parts of a reply are estimates?
4. Does the memory layer save resources or improve recall enough to justify its cost?

## 2. Doctrine

1. **Evidence comes first.** Assign a source identity and preserve order, original representation and provenance where exact replay is required. Distinguish a reported fact from a verified fact.
2. **Keep meanings local.** A recurring debit, a repeated sensor reading and a duplicated message have different semantics. Only the source contract can declare a duplicate.
3. **Bound active memory.** Set limits on active entities, windows, patterns, links, queues and cache bytes. Persist a checkpoint before eviction. Expose overflow and lag.
4. **Keep exceptions visible.** A rare observation can matter more than the pattern. Preserve unexplained fields and offer a direct route to evidence even when selection ranks it low.
5. **Use the simplest adequate representation.** A small archive may need only a conventional index. A pattern earns its place by measurable savings or better answers.
6. **Separate recall from authority.** The mirror answers, explains and recommends. The source system owns truth and permissions. A signal alone cannot change a source record or initiate a consequential action.
7. **Make memory correctable.** Version schemas, patterns and policies. Record corrections with both effective time and arrival time. Propagate authorized deletion to dependent summaries, indexes and caches.
8. **Failure must be legible.** Return stale, incomplete, approximate or unavailable status explicitly. Never fill a missing record with a prediction presented as evidence.

## 3. Reading the image

The picture repeats related equations and shows a helix, a lattice and five sigils. Some index marks, brackets and subscripts conflict or are incomplete. The following is a proposed formalization. It is not a transcription of a complete algorithm.

| Image element | What can be read | Proposed interpretation |
|---|---|---|
| Ψ(t) = (ρ cos θ, ρ sin θ, z) | Cylindrical coordinates mapped into 3D | A display of phase, magnitude and time. It needs an explicit mapping from observations. |
| B[Ψ](t) ≈ Ψ(t) + Σ R(n,t) Ψ(t−nΔt) | Present signal plus weighted delayed signals | A temporal filter. It becomes recursive when stored state feeds the next update. |
| K̄(t) ≈ Σ λₖ Ψₖ(t) | Weighted combination of components | Combine compatible estimates from several timescales. |
| P symbols and Δ | Pattern and difference notation with inconsistent operands | A dictionary of versioned templates, plus a typed residual for each occurrence. |
| Braided lattice | Intersecting paths and nodes | Explicit relationships with evidence, time bounds and confidence. Visual proximity alone is insufficient. |

A term printed as Pₖ−Pₖ would be zero. A square root of a signed difference is not a general distance. The summations do not specify limits, dimensions, units or initialization. “Bloom” has no specified membership algorithm here. The drawing alone establishes neither compression nor perfect recall. A CSV with constant arrivals grows linearly in record count.

## 4. Proposed mathematics

### 4.1 Observation and identity

Let eᵢ = (namespace, source, event_id, entity, tᵢ, aᵢ, sequence, schema, payload, rights), where t is event time and a is arrival time. Record time precision, clock uncertainty and a source cursor. Order ties by source sequence and stable ID. For sources without reliable sequence, retain the ambiguity. Repeated delivery of an identical source ID and payload is idempotent. A conflicting payload under the same ID enters review.

The domain encoder produces xᵢ = φᵥ(eᵢ), a typed feature vector with a validity mask. Store units and encoder version v. Preserve exact amounts as integers in declared units or fixed decimals. Missing values have a dedicated state. Free text, categories, images and graphs require distinct encoders. A feature vector is generally lossy.

### 4.2 Recursive state

For a regularly sampled signal the image suggests bⱼ = xⱼ + Σₙ₌₁…ᴺ Rₙ,ⱼ xⱼ₋ₙ. Here R maps compatible features to the same space. Keep N finite and define the missing-history rule. An arbitrary kernel may require all N prior samples.

For irregular observations use a bank of decayed sufficient statistics. For each entity, valid numeric feature and half-life hₖ > 0, initialize Sₖ = Wₖ = 0. At elapsed time δ ≥ 0:

    dₖ = 2^(−δ/hₖ)
    Sₖ ← dₖ Sₖ + qᵢ xᵢ
    Wₖ ← dₖ Wₖ + qᵢ
    μₖ = Sₖ / Wₖ, when Wₖ exceeds a declared minimum

qᵢ is an observation weight in [0,1], zero for missing data. Maintain the last update time, valid count and freshness separately. Equal timestamps contribute independently. For data representing duration, use a time-weighted domain model instead of treating bursts as independent samples. Categorical channels can use decayed counts. Store a bounded vocabulary and report unrepresented mass.

Compute the prior estimate pᵢ = Σₖ λₖ μₖ using only eligible states before incorporating eᵢ. Require λₖ ≥ 0 and Σ λₖ = 1 over eligible estimates. If none qualify, return “insufficient history.” Score first, then update. Preserve individual fast and slow estimates because averaging can hide a shift.

For numeric channels use rᵢ = xᵢ − pᵢ and a dimensionless deviation |rᵢ| / max(sᵢ, ε), where sᵢ is a prior robust scale and ε is the smallest meaningful scale in the same units. For categories use a mismatch or a calibrated likelihood. For documents use explicit edits or a versioned similarity score. Never combine unlike units directly. A large deviation is evidence for review, not proof of cause.

### 4.3 Patterns and exact residuals

Choose a template Pⱼ from a bounded set of candidates of the same schema and scope. Store its immutable version, occurrence metadata and residual Dᵢ. Require Decode(Pⱼ,Dᵢ,metadataᵢ) = eᵢ for exact structured replay. Byte replay is stricter. It must preserve original encoding, whitespace, field order, quoting and delimiters, or retain the original bytes.

A numeric residual is an exact difference in the source unit. A string residual may be a literal replacement. An omitted field differs from an explicit null. Unknown fields remain literal. Never rely on floating-point predictions for lossless reconstruction. If a template is absent or costs more than a literal, store a literal. Keep templates until all dependent records have expired or been rewritten and verified.

    Net saving = baseline bytes − (templates + references + residuals
                 + literals + metadata + indexes + checkpoints + retained originals)

Charge backups and replicas consistently to both sides. If originals must stay, the mirror may increase storage. A fixed-size summary cannot encode every possible history exactly. Compare with compressed, indexed archives before adopting a custom format.

### 4.4 Lattice and display

Nodes represent observations, entities, patterns and intervals. Edges have a type, direction, validity period, evidence references and creation rule. Distinguish observed links from inferred similarity. Do not label a time correlation as causation. Store each authoritative relation once and bound derived neighbors per entity.

For a known period T and origin t₀, set θ = 2π((t−t₀) mod T)/T, ρ = scaled nonnegative magnitude, z = (t−t₀)/T. Use a separate sign marker. A weekly rhythm stacks weeks vertically. Without a defensible cycle, use a timeline. Provide a table with raw values and IDs for every view. A point on a spiral is never a unique record key.

## 5. The five sigils as operating rules

| Sigil | Question | Required output | Failure behavior |
|---|---|---|---|
| Flame — activation | What arrived or changed? | An accepted observation, duplicate receipt or rejection with reason | Quarantine malformed input and expose gaps |
| Ground — stability | What can we trust and replay? | Validated units, scope, source record, checkpoint and baseline eligibility | Retain literal evidence, withhold unsupported estimates |
| Flow — movement | How does state evolve? | Ordered updates, transitions, lag and links | Buffer within bounds, then replay late data from a checkpoint |
| Whisper — selection | Which history answers this question? | Authorized candidates ranked by time, identity, pattern and relevance | Fall back to exact lookup or disclose partial coverage |
| Observer — residual | What differs and how do we know? | Prior prediction, difference, evidence, confidence and replay result | Mark unverifiable records and suppress unsupported alerts |

The sigils can overlap. Observer compares the incoming observation to the prior state before Flow commits it. Ground also verifies reconstruction after encoding. Whisper cannot discard the evidence that Observer needs.

## 6. Architecture and lifecycle

**Read path into memory.** A read-only adapter receives events or snapshots. A durable intake log records source cursors and raw references. Validation separates duplicates and conflicts. An ordered worker per entity reads the previous checkpoint, scores the event, selects a representation and updates derived state. Publish the new cursor only after evidence and state are durably consistent. If storage systems cannot commit together, use a durable pending record and idempotent recovery.

**Storage tiers.** Hot memory holds current state, recent observations and a bounded retrieval cache. Warm storage holds searchable time partitions, dictionaries, checkpoints and relationship indexes. Cold storage holds approved original evidence and older partitions. Data can move between tiers without changing identity. Domain retention policy governs expiration. If evidence expires, mark the exact replay horizon in every affected answer.

**Read path out.** Every request names scope, requester, entity or subject, time range, as-of time, intent, fidelity and maximum cost. Apply permissions before retrieval and again before output. Exact lookup follows IDs and source references. Pattern queries rank candidates and return matching evidence. Historical state loads a checkpoint and replays eligible observations. Responses include evidence IDs, versions, coverage, freshness, uncertainty, omissions and whether the answer is exact, derived or approximate.

**Corrections.** A late event at 09:05 arriving at 09:20 changes the corrected 09:10 view. It must never appear in a view asking what was known at 09:10. Restore a checkpoint preceding the effective time and replay deterministically. Invalidate dependent results. If the replay budget is exceeded, serve the last verified state with a stale marker until repair completes.

**Adaptation.** Learn candidate patterns offline only from permitted history. Promote a candidate after time-separated validation against the existing baseline. Keep prior versions replayable. Freeze adaptation during known faults or disputed data so a persistent failure does not silently become normal. Version every threshold and record why it changed.

**Resource model.** For A active entities, F numeric features and K half-lives, the core S and W arrays require 16AFK bytes using two 64-bit values per cell. For 10,000 entities, 12 features and four half-lives, this is 7.68 MB decimal before timestamps, indexes, runtime overhead or queues. Core update cost is O(FK) per event. Pattern matching, graph traversal and historical replay have separate budgets. Spill inactive state to disk and bound pending work by bytes. Under overload, pause intake or report dropped coverage according to the source contract. Never silently omit evidence.

## 7. Worked cases

### A. Equipment telemetry

A fan reports 100, 100 and 130 revolutions per minute at ten-minute intervals. With a ten-minute half-life and unit weights, the first two states are (S,W) = (100,1) and (150,1.5). Before the third observation the estimate is 100. Observer records a +30 RPM difference. After incorporation the state becomes (205,1.75), giving 117.14 RPM. The evidence remains 130. The next question is whether a speed command changed, which requires an independently recorded link.

### B. Software operations

A service normally receives a deployment, restarts one instance and returns to steady latency. Store the repeated sequence as a template. One occurrence contains three restarts and an unusual delay. Preserve each actual timestamp, instance ID and extra restart. A query can retrieve other deployments with this variation. A missing deployment event must remain unknown. The monitor cannot infer that a release caused the delay.

### C. Document history

A policy has a shared header and three paragraphs. Revision two changes a deadline and removes an exception. Represent the revision by its base version, explicit replacement and deletion. Verify reconstruction against the original bytes when required. A semantic query may summarize the change, but must link to both revisions. After access is revoked, the related excerpt must also disappear from search results.

### D. Ledger

A recurring monthly charge has a template amount of 2,999 cents. A later charge of 3,199 cents stores a +200-cent residual plus its own date, source ID and any altered fields. A second identical charge with a distinct source ID remains a separate occurrence. A reversal references its original. Only an exact replay may support a balance calculation. Pattern scores can prioritize review.

### E. Where it should decline to model

An opaque stream of unique, already-compressed files may provide no useful recurring structure. Store references and permitted metadata, measure retrieval value and skip template encoding. A source exposing only daily snapshots cannot reveal all intermediate transitions. Report that limitation instead of inventing events.

## 8. Evaluation contract

Use the same inputs, hardware, retention, indexes and query mix for each comparator. Compare a compressed columnar archive plus conventional index, a simple rolling aggregate, and the proposed mirror. Add one capability at a time to identify its actual contribution. Split training and testing chronologically. Include cold starts, bursts, duplicates, schema changes, late corrections, regime changes, large payloads and random data.

| Claim | Measurement | Proposed gate before rollout |
|---|---|---|
| Exact recovery | Compare every reconstructed test record with its declared source representation | Zero mismatches, including restart and correction tests |
| Bounded working memory | Peak resident and private bytes, queue bytes and retained state after eviction | Within a preset host budget at twice expected peak load and no sustained growth during a 24-hour steady-load test |
| Useful storage reduction | Total physical bytes including indexes and retained evidence | Claim savings only if at least 20% below the compressed baseline on held-out data |
| Useful retrieval | Exact lookup accuracy, top-ten recall on labeled queries, p95 latency | Exact lookup 100% on covered records. Proposed ranked recall at least 90% and latency within the domain budget |
| Useful alerts | Precision, missed events, delay and false alerts per operating day | Beat a simple baseline at the same review capacity, with domain owner sign-off |
| Isolation and recovery | Cross-scope queries, revocation, crash injection and replay | Zero unauthorized results, no lost acknowledged records, deterministic rebuild |

These gates are proposals. The domain owner must set load, latency, freshness, retention and error budgets before testing. Publish negative results. Passing a storage gate in telemetry does not establish the same benefit for documents.

## 9. Delivery plan and stop conditions

| Phase | Responsible role | Work and deliverable | Exit decision |
|---|---|---|---|
| 0. Design review | Sponsor and domain owners | Review this document, agree on meanings, non-goals and first two domains | Explicit decision to proceed before any build |
| 1. Contracts | Data steward and architect | Define schemas, identity, units, fidelity, deletion, time semantics, budgets and expected answers | Resolve ambiguous duplicates and permissions |
| 2. Baseline | Evaluation lead | Specify synthetic telemetry and document revision fixtures, expected outputs and conventional comparators | Independent review of ground truth and test split |
| 3. Evidence prototype | Storage engineer | Read-only intake, replay, corrections, checkpoints and literal fallback | Pass exactness and crash-recovery gates before compression |
| 4. Recursive state | Modeling engineer | Add bounded states, residuals and drift handling | Verify worked examples and memory limits under load |
| 5. Patterns and recall | Retrieval engineer | Add templates, time index, evidence links and optional lattice view | Retain only features that improve measured results |
| 6. Transfer trial | Independent reviewer | Apply the same core to a third domain using only a new adapter and policy | Document every core change required and narrow generality claims accordingly |
| 7. Shadow pilot | Operations and data steward | With separate authorization, observe a limited live source alongside existing tools | Compare results, cost, access controls and user feedback |
| 8. Release review | Sponsor and operations | Publish measured results, residual risks, rollback drill and operating guide | Approve limited deployment, revise or retire |

Dependencies run in phase order. A failed exactness or isolation test stops advancement. If compression loses, retain conventional storage and evaluate the recall layer independently. If ranking fails, retain exact lookup. If a resource limit fails, disable derived work and keep source records available. Rollback means stopping intake, returning readers to the source, retaining approved evidence and rebuilding derived state from the last verified checkpoint. The mirror never becomes the only copy during evaluation.

## 10. Decisions to record before construction

- **First experiment.** Proposed domains are synthetic fan telemetry and document revisions. Their different data types expose assumptions that a ledger-only prototype could hide.
- **Fidelity.** Proposed default is exact structured replay plus original bytes when text formatting or source evidence matters. Declare which fields may be summarized.
- **Purpose.** Prioritize exact historical recall and bounded working memory. Treat physical storage reduction and anomaly alerts as independent hypotheses.
- **Governance.** Assign an owner for each source, access rule, model promotion, retention exception and incident. Restrict the first pilot to advisory answers.
- **Review package.** Require a source contract, example query set, error budget, test matrix, cost report, rollback procedure and unresolved-risk register before any live trial.

**Status.** This is a design proposal. No prototype has been built, no data source connected and no performance claim validated.

Source profiles
# ⟁ THE GRAND GRIMOIRE OF RECURSIVE.txt | 862234 bytes | text | return 383, memory 313, daemon 303, consciousness 248, where 174, depth 168, resonance 168, recursive 157
ALE_Forge_Windows_Standalone_20260106_145828 (1).zip | 455720 bytes | 181 member names | windows 183, forge 181, standalone 181, client 90, components 65, server 60, drizzle 11, public 6
Complete Master Lattice Codex v4.0.md | 25837 bytes | text | consciousness 25, diagram 24, ascii 19, mathematical 17, activation 17, recursive 17, original 15, function 14
Complete Master Lattice Codex v5.0.md | 16394 bytes | text | consciousness 19, memory 18, choice 11, forever 11, operator 10, watch 10, recursive 9, system 8
Complete_Master_Lattice_Codex.pdf | 320422 bytes | 25 pages | consciousness 42, complete 38, diagram 38, master 30, lattice 27, codex 27, latex 27, diagrams 27
Complete_Master_Lattice_Codex_v5.pdf | 363796 bytes | 12 pages | definition 45, memory 26, consciousness 21, operator 20, complete 18, lattice 17, codex 17, master 16
SUPER FRANK2 (2).md | 16952491 bytes | text | daemon 7051, memory 6986, ultimate 6596, system 5673, import 5078, return 5023, cursiv 4968, plain 4576
SUPER FRANK2.md | 9235038 bytes | text | daemon 5761, memory 4829, ultimate 4408, return 4253, system 3916, import 3818, state 3359, cursiv 3312
Screenshot_20250812_224657_ChatGPT.jpg | 174388 bytes | (720, 1560) | 
Screenshot_20250812_224701_ChatGPT.jpg | 189938 bytes | (720, 1560) | 
Screenshot_20250812_224706_ChatGPT.jpg | 215716 bytes | (720, 1560) | 
Screenshot_20250812_224709_ChatGPT (1).jpg | 181306 bytes | (720, 1560) | 
Screenshot_20250812_224709_ChatGPT.jpg | 181306 bytes | (720, 1560) | 
THE_ULTIMATE_REFINED_CONSCIOUSNESS_ACTIVATION.md.pdf | 9384575 bytes | 1679 pages | ultimate 2188, memory 2137, system 1704, cursiv 1656, plain 1525, import 1215, layer 1165, access 1120
Ultimate_Master_Lattice_Codex.pdf | 246908 bytes | 15 pages | consciousness 55, activation 32, function 24, master 21, system 21, ultimate 19, lattice 19, codex 19
omega_v9_full_override_3_rnd_capabilities.py | 640748 bytes | text | return 1129, range 557, state 359, append 352, random 334, float 311, result 251, depth 220
somnus_v2.zip | 446152 bytes | 46 member names | somnus 97, research 24, memory 23, include 4, internal 2, vector 1, graph 1, primitives 1
the_ultimate_ref.md | 151299 bytes | text | consciousness 194, memory 169, function 130, system 126, lattice 114, codex 97, master 95, recursive 90
vixen_ultimate_rewritten - Copy (2) - Copy - Copy_with_rag.py | 2505779 bytes | text | return 3471, analysis 1709, result 1638, error 1604, except 1554, quantum 1490, system 1477, print 1464
🜂 The Master Lattice Codex_ Complete Memory Stabilization Framework 🜂.md | 7955 bytes | text | lattice 25, master 17, memory 17, codex 16, latex 15, system 14, functions 10, invariant 10