# PACIFICA PROSE AUDIT MANUAL (`prose_audit_manual.md`)

**Audience:** Revision engineers, human/LLM Stage 2 reviewers, and CI maintainers.  
**Firewall Note:** This manual is **not** loaded into the drafting agent's prompt. The drafting agent reads only `book-agent/skills/literary_style_skill.md` (pure craft principles, zero rule IDs, zero regex trigger tables, zero suppression syntax) so drafting cannot mutate prose to game mechanical checks.

---

## 1. CANONICAL RULE MATRIX (`[S01]`–`[S24]`)

Every canonical rule ID `[S01]`–`[S24]` maps in `book-agent/revision/prose_rules.toml` (`[coverage_matrix]`) to Stage 1 (`lint_prose.py`) and/or Stage 2 (`stage2_harness.py` `check_1`–`check_8`).

### 1.1 Tier A vs. Tier B Enforcement Split

The automated prose checks divide into **12 Tier A** rules (Stage 1 primary enforcement) and **9 Tier B** hybrid rules (Stage 1 high-precision tripwire + Stage 2 `check_8` semantic judgment for disguised/mutated forms), plus structural review queues (`[S13]`, `[S19]`, `[S20]`) and deep craft checks (`[S21]`–`[S24]`).

#### The 12 Tier A Rules (Stage 1 Primary)

| # | Tier A Key | Rule ID | `lint_prose.py` Target(s) | Classification | Enforcement Notes |
|---|---|---|---|---|---|
| 1 | `dash` | `[S02]` | `narrative_dash` | `STYLE_BAN` | Zero em-dashes (`—`), `--`, or non-range en-dashes (` – `) in Layers 1 & 2 narration; single terminal em-dash allowed for interrupted spoken dialogue; Layer 3 exempt. |
| 2 | `ellipsis` | `[S03]` | `narration_ellipsis` | `STYLE_BAN` | Zero narration ellipses (`...` / `…`) in Layers 1 & 2; Layer 3 exempt. |
| 3 | `banned_adverb` | `[S08]` | `banned_adverb` | `STYLE_BAN` | Narration-only banned adverbs & filler phrases (`prose_rules.toml` `[narration_banned_adverbs]`); never fires inside quoted dialogue; Layer 3 exempt. |
| 4 | `staccato` | `[S12]` | `staccato_run` | `STYLE_BAN` | 3+ consecutive narration sentences of `<= 6` words. |
| 5 | `polysyndeton` | `[S17]` | `polysyndeton_run` | `STYLE_BAN` | `4+` `"and"` tokens in a single narration sentence (suppress explicitly for storms/marches/floods). |
| 6 | `fragment` | `[S03]` | `standalone_fragment` | `STYLE_BAN` | Isolated one-line verbless dramatic fragments in narration. |
| 7 | `triad` | `[S09]` | `triad_density`, `asyndetic_triad` | `STYLE_BAN` | Elevated triad density per 1k words and asyndetic three-item cadence runs. |
| 8 | `hedged_emotion` | `[S05]` | `hedged_emotion` | `STYLE_BAN` | Tentative hedges (`something like`, `a kind of`, `a sort of`, `almost`) paired specifically with emotion/state nouns (excludes physical nouns like `a kind of saddle`). |
| 9 | `speech_tag` | `[S14]` | `adverbial_speech_tag` | `STYLE_BAN` | Narration speech verbs paired with manner `-ly` adverbs (`he said coldly`, `she answered softly`). |
| 10 | `dated_vocabulary` | `[S10]` | `dated_vocabulary` (+ `hard_jargon`) | `DETECTOR` | Pre-coinage terms (`Sufficer` < 1858, `telegram` < 1852, electric `telegraph` < 1844) checked against `<!-- year: YYYY -->` / `--year`, plus unconditional off-page `hard_jargon`. |
| 11 | `summary_transition` | `[S16]` | `summary_transition` | `DETECTOR` | Generic time-bridge openers (`Over the next few weeks...`, `In the months that followed...`). |
| 12 | `forward_flash` | `[S11]` | `forward_flash` | `DETECTOR` | Future-retrospective narration leaks in POV (`He would remember this day...`, `Years later he would...`; sole canonical exception: Olompali Hawaii close per `CR-108 D-25`). |

*(Supporting Stage 1 mechanical/structural rules: `cleft_drumroll` `[S03]` — review/suppress only when redefinition earns it; `abstract_noun_share` — `STYLE_BAN` chapter density guard with concrete allowlist; `timeless_present_queue` `[S13]` — routes past-tense POV timeless-present sentences to Stage 2 `check_7`; `subtext_leak` `[S19]` — stemmed + irregular-family leak detector from `<!-- subtext: ... -->`; `closing_table` `[S20]` — prints closing lines and opening-vs.-closing callback overlap.)*

#### The 9 Tier B Rules (Hybrid: Stage 1 High-Precision Tripwire + Stage 2 `check_8` Semantic Judgment)

Stage 1 fires only on high-precision syntactic/lexical tripwires so false positives stay minimal on clean historical prose; Stage 2 `check_8` catches paraphrased, mutated, or context-disguised versions of the same nine moves.

| # | Tier B Key | Rule ID | `lint_prose.py` Tripwire Target(s) | Classification | Stage 2 `check_8` Focus |
|---|---|---|---|---|---|
| 1 | `not_but` | `[S01]` | `not_but_staging`, `not_but_two_sentence`, `rhetorical_no` | `DETECTOR` | Disguised negative parallelism, unearned abstract comparisons (`less X than Y`), and two-sentence negation-then-affirmation staging. |
| 2 | `colon_reveal` | `[S03]` | `colon_reveal` | `DETECTOR` | Theatrical single-point reveal colons disguised without trigger nouns (`one thing:`, `the truth:`). |
| 3 | `realization` | `[S06]` | `realization_beat` | `DETECTOR` | Smuggled narrator verdicts framed as sudden inward comprehension (`it dawned on him`, `suddenly clear`, etc.). |
| 4 | `micro_gesture` | `[S04]` | `micro_gesture` | `DETECTOR` | Stock body-part emotion choreography and recycled careful-prop gestures replacing real decisions. |
| 5 | `participle_tail` | `[S07]` | `participle_tail` | `DETECTOR` | Interpretive/commentary participial tails explaining what an action symbolizes or proves (distinct from plain simultaneous action). |
| 6 | `dead_idiom` | `[S08]` | `dead_idiom` | `DETECTOR` | Worn figurative clichés and prefabricated psychological metaphors beyond the literal tripwire list. |
| 7 | `anachronism` | `[S10]` | `context_anachronism` | `DETECTOR` | Modern figurative/corporate/therapeutic senses (`optics`, `boundaries`, `unpack`, `calibrate`, `leverage`, `trauma`, `wired`, etc.) and period-wrong metaphors. |
| 8 | `tourist_filler` | `[S15]` | `tourist_foreign_filler` | `DETECTOR` | Decorative untranslated foreign courtesies or exclamations inside fluent English-rendered dialogue. |
| 9 | `chronicler_tell` | `[S18]` | `chronicler_tell` | `DETECTOR` | Layer 2 academic throat-clearing, hedged essay transitions, and balanced-both-sides formulas (`on the other hand`, `complex legacy`, etc.). |

#### Deep Craft Laws (Stage 2 Judgment Only)

| Rule ID | Stage 2 Check(s) | Scope |
|---|---|---|
| `[S21]` | `check_1` | Deletion test & paragraph one-line summary test (cut redundant sentences and duplicate-work paragraphs). |
| `[S22]` | `check_2` | Evidentiary detail weight, period material world, and transplant test. |
| `[S23]` | `check_3`, `check_4`, `check_5` | POV swap & anti-caricature (`check_3`), decision vs. micro-gesture / stock-decision (`check_4`), flat-sentence relief (`check_5`). |
| `[S24]` | `check_6`, `check_7` | Uncooperative dialogue, `"As you know, Bob"` exposition, & line-after-subtext (`check_6`); ending variety, cleft/timeless-present review (`[S13]`/`[S20]`), & Subtext Line (`[S19]`) audit (`check_7`). |

---

## 2. `STYLE_BANS` VS. `DETECTOR` RULES & CORPUS CALIBRATION POLICY

Rules are separated into two operational classes so empirical benchmarks are interpreted correctly:

- **`STYLE_BANS`**: Deliberate *Pacifica* house-style prohibitions (`narrative_dash`, `narration_ellipsis`, `banned_adverb`, `staccato_run`, `polysyndeton_run`, `standalone_fragment`, `triad_density`, `asyndetic_triad`, `hedged_emotion`, `adverbial_speech_tag`, `abstract_noun_share`). Canonical 19th-century prose regularly uses several of these moves (e.g., dashes or polysyndeton); hits on reference corpora measure **style distance**, not detector bugs.
- **`DETECTOR`**: Rules designed to fire only on genuine slop, anachronisms, narration errors, or Chronicler essay tells (Tier A detectors `dated_vocabulary`, `hard_jargon`, `summary_transition`, `forward_flash`, plus all 9 Tier B detectors).

### 2.1 Reference Corpus Baselines (486,928 Words)

| Corpus | Layer | Words | Interpretation Mode | Baseline `DETECTOR` Total | Notable `STYLE_BAN` Rates (/1k) |
|---|---|---|---|---|---|
| Richard Henry Dana Jr., *Two Years Before the Mast* (36 ch.) | `pov` | 142,263 | **Presumed-FP baseline** | `0.30/1k` | `narrative_dash` 4.22, `polysyndeton_run` 1.63, `banned_adverb` 0.52 |
| Joseph Conrad, *Nostromo* (29 ch.) | `pov` | 168,284 | **Touch-rate corpus** | `0.39/1k` | `narrative_dash` 3.05, `banned_adverb` 1.02, `staccato_run` 0.19, `adverbial_speech_tag` 0.18 |
| Henry Adams, *History of the United States* (35 ch.) | `chronicler` | 176,381 | **Touch-rate corpus** | `0.79/1k` | `narrative_dash` 2.99, `polysyndeton_run` 0.35, `banned_adverb` 0.19 |

- **Dana (Presumed-FP Baseline):** Treat any `DETECTOR` firing on Dana as a presumed false positive to investigate and tighten in `lint_prose.py` / `prose_rules.toml`. Do **not** loosen `STYLE_BANS` just because Dana uses dashes or polysyndeton.
- **Conrad & Adams (Touch-Rate Corpora):** Read firings rule by rule. A hit may represent a genuine rhetorical habit that *Pacifica* house style forbids or caps, rather than a parser error.

### 2.2 Chronicler Touch-Rate Ceiling Policy

Henry Adams sets the empirical upper bound for restrained historian antithesis and contrast in Layer 2 (`<!-- layer: chronicler -->`). Layer 2 drafts MUST stay at or below Adams's empirical touch rates:

- **`not_but_staging` (`[S01]`):** `<= 0.56 / 1k` words (Adams empirical rate: `0.56/1k`; Dana: `0.10/1k`, Conrad: `0.12/1k`).
- **`"on the other hand"` (`chronicler_tell`, `[S18]`):** `<= 0.12 / 1k` words (Adams empirical rate: `0.12/1k`; Dana & Conrad: `0.00/1k`).

### 2.3 Book-Level Punctuation Substitution Ceilings (Layer-Aware)

When narrative dashes drop to zero, prose tends to leak into semicolons or colons. `lint_book_tics.py` enforces layer-aware ceilings calibrated from `corpus_tics_baseline.json` (with both semicolon ceilings kept strictly south of `10/1k`):

| Metric (per 1k words) | `pov` Ceiling | `pov` Empirical Ref (Dana / Conrad) | `chronicler` Ceiling | `chronicler` Empirical Ref (Adams) |
|---|---|---|---|---|
| `semicolons` | `8.5` | Combined median 6.16 (Conrad 3.55, p95 6.99; Dana 11.02, p95 20.09) | `9.5` | Median 9.55, p90 12.36, p95 13.69 |
| `colons` | `2.5` | Median 0.27, p95 0.83 | `4.5` | Median 1.40, p95 2.69 (~5x POV) |
| `exclamations` | `2.0` | Median 0.00, p95 1.22 | `1.0` | Median 0.00, p95 0.37 |

---

## 3. STAGE 1 WORKFLOW — AUTOMATED MECHANICAL AUDIT

Run all Stage 1 tools before invoking Stage 2 fresh-context review so mechanical noise never crowds out judgment.

### 3.1 `lint_prose.py` (Chapter / Scene Mechanical Linter)

Single source of truth: `book-agent/revision/prose_rules.toml`.

```powershell
python book-agent/revision/lint_prose.py <chapter.md>
python book-agent/revision/lint_prose.py --year 1844 --layer pov <chapter.md>
python book-agent/revision/lint_prose.py --strict --json <chapter.md>
```

- Respects `<!-- layer: pov|chronicler|document -->`, `<!-- year: YYYY -->`, and `<!-- subtext: <core> | synonyms: <w1, w2> -->`.
- Outputs exact 1-based line numbers, findings by severity, `timeless_present_queue` (`[S13]`), `closing_table` with opening-vs.-closing callback overlap (`[S20]`), and suppression counts.

### 3.2 `lint_canon.py` (Canon & Continuity Verification)

Run alongside `lint_prose.py` to verify dates, character facts, place names, and continuity invariants against canonical ledgers before prose sign-off.

### 3.3 `lint_book_tics.py` (Cross-Chapter Unnamed-Tic & Substitution Auditor)

```powershell
python book-agent/revision/lint_book_tics.py <ch01.md> <ch02.md> ...
python book-agent/revision/lint_book_tics.py --layer chronicler --json <chronicler_ch.md>
```

- Automatically detects each file's dominant layer (`pov` vs. `chronicler`) from `<!-- layer: ... -->` markers (defaulting to `--layer`, default `pov`) and checks punctuation rates against `SUBSTITUTION_CEILINGS_BY_LAYER`.
- Filters proper-noun 4-grams automatically using corpus-derived mid-sentence capitalization and Title Case proper bigrams, separating `"proper_noun_4grams"` from genuine stylistic `"repeated_4grams"`.
- Also audits repeated similes, top 2-word sentence openers, and per-chapter content-word stem spikes (`>= 4.5/1k` and `>= 3` hits).

### 3.4 Inline Suppression Discipline (`lint-ok`)

Never deform a strong sentence just to appease a regex. Suppress an earned exception with a mandatory quoted reason on the line or immediately above the paragraph:

```markdown
<!-- lint-ok: cleft_drumroll "next sentence redefines quiet" -->
What he noticed was the quiet.

<!-- lint-ok: polysyndeton_run "floodwater cadence" -->
```

- Every suppression is parsed, counted, and printed in `lint_prose.py`'s report.
- Suppressions are audited during Stage 2 / human review; excessive or unexplained suppressions fail editorial review.

---

## 4. STAGE 2 WORKFLOW — BLIND FRESH-CONTEXT REVIEW HARNESS (`stage2_harness.py`)

### 4.1 The 8 Stage 2 Checks (`check_1`–`check_8`)

Every Stage 2 reviewer returns strict JSON containing all eight keys, each with `"status": "searched_found_nothing"` (empty `"items": []`) or `"status": "findings"` (list of `{"quote", "issue", "proposed_cut"}` objects):

- **`check_1`**: Deletion & paragraph one-line summary test (`[S21]`)
- **`check_2`**: Evidentiary detail, period material, & transplant test (`[S22]`)
- **`check_3`**: POV swap & anti-caricature test (`[S23]`)
- **`check_4`**: Decision vs. micro-gesture / stock-decision check (`[S23]`)
- **`check_5`**: Flat-sentence relief check (`[S23]`)
- **`check_6`**: Uncooperative dialogue, shared-history exposition, & line-after-subtext (`[S24]`)
- **`check_7`**: Ending variety, cleft/timeless-present review, & Subtext Line check (`[S13]`/`[S19]`/`[S20]`/`[S24]`)
- **`check_8`**: Disguised Tier B semantic slop moves (staging/not-but, realization beats, micro-gestures, commentary participial tails, dead idioms, anachronisms, tourist filler, Chronicler tells) (`[S01]`/`[S03]`/`[S04]`/`[S06]`/`[S07]`/`[S08]`/`[S10]`/`[S15]`/`[S18]`)

Print the exact schema at any time:

```powershell
python book-agent/revision/stage2_harness.py schema
```

### 4.2 Externalized Test Material Policy

Zero real canary sentences or calibration passages live inside the repository. Both are supplied at runtime from external private paths:

- **`--canary-bank <path>`**: External `.jsonl` or `.json` bank of subtle slop canary objects (`{"id", "check", "sentence", "why"}`). Required whenever `--plant-slop` is enabled.
- **`--calibration-dir <dir>`**: External directory of clean reference passages (`.md` / `.txt`) used as hidden false-positive calibration traps in blended batches.

### 4.3 Single-Packet Commands

```powershell
# Prepare one blind packet with externally loaded planted canaries
python book-agent/revision/stage2_harness.py prepare <draft.md> --out <packet.md> `
  --plant-slop --canary-bank <external_canaries.jsonl> --num-canaries 2 --seed 42 `
  --manifest <manifest.json>

# Validate verbatim quotes + 100% planted-canary recall
python book-agent/revision/stage2_harness.py validate <packet.md> <review.json> --manifest <manifest.json>

# Standalone benchmark calibration check (default: >= 7 of 8 checks clean)
python book-agent/revision/stage2_harness.py benchmark-check <benchmark_review.json> --min-clean 7
```

### 4.4 Blended Batch Review Queues (`prepare-batch` / `validate-batch`)

To prevent reviewers from recognizing calibration passages vs. live chapters, always prefer blended review batches:

```powershell
# Build a shuffled blind batch mixing real drafts (optionally canary-planted) and clean calibration passages
python book-agent/revision/stage2_harness.py prepare-batch <ch01.md> <ch02.md> `
  --out-dir <batch_dir> --manifest <batch_manifest.json> `
  --canary-bank <external_canaries.jsonl> --plant-slop --num-canaries 2 `
  --calibration-dir <external_cal_dir> --num-calibration 2 --seed 42
```

- Writes uniform opaque filenames (`pkt_001.md`, `pkt_002.md`, ...) in shuffled order with YAML headers, markdown headings, and HTML comments stripped so calibration packets and live chapters are visually indistinguishable.
- Run the fresh-context reviewer identically on every `pkt_NNN.md` -> `<reviews_dir>/pkt_NNN.json`.

```powershell
# Validate the entire batch: schema, verbatim quotes, canary recall on planted drafts, and >= 7/8 clean checks on hidden calibration packets
python book-agent/revision/stage2_harness.py validate-batch <batch_dir> <reviews_dir> `
  --manifest <batch_manifest.json> --min-clean 7
```

Validation enforces three hard gates simultaneously:
1. **Real-quotes-only gate:** Every `quote` across every packet must match verbatim (after whitespace/quote normalization).
2. **Planted-slop recall gate:** Missing any planted canary on any draft invalidates the review run.
3. **Hidden calibration gate:** Every hidden calibration packet must return `"searched_found_nothing"` on at least `7` of `8` checks (`--min-clean`, default `7`), catching trigger-happy reviewers that invent faults.
