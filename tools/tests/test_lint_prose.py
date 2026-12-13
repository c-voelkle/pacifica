#!/usr/bin/env python3
"""
Comprehensive regression test suite for:
- manuscript/style/prose_rules.toml (including hits/passes embedded examples & coverage matrix)
- tools/lint_prose.py (S01–S20, manuscript chapter format, lint-ok suppressions, dated vocabulary)
- tools/lint_book_tics.py (repeated 4-grams, similes, openings, word spikes, punct substitution)
- tools/stage2_harness.py (blind packet, verbatim-quote gate, planted canaries, benchmark calibration)
"""

from __future__ import annotations

import re
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = TOOLS_DIR.parent
sys.path.insert(0, str(TOOLS_DIR))

import lint_book_tics  # noqa: E402
import lint_prose  # noqa: E402
import stage2_harness  # noqa: E402


BENCHMARK_TEXT = """Monterey that October smelled of hides. They lay stacked at the landing like slates, stiff as doors, and the tallow sat beside them in skins, and when the wind came off the bay the whole town smelled of what it sold. Behind that was pine smoke, and behind that dust. It had not rained since spring. The hills above the presidio were the colour of a lion, and the cattle on them had started to show their hips.

Elias had been in the country five weeks and in the customs house three. He walked to it each morning past women who were counting their hens. They counted them aloud, at the door, before they did anything else, and then looked down the street toward the barracks. The governor's soldiers fished for poultry over the walls with a kernel of corn on a line. Nobody shouted about it any longer. A thing that happens every day stops being news and turns into a sum.

What he noticed was the quiet. The town had three hundred soldiers in it who had not been paid, a governor who was said to be a gentleman and was certainly ill, an American frigate in the bay whose officers went hunting with the very men they were watching, and a militia that had been armed in the summer against the Yankees and then told to go home and keep the muskets. All of it sat together in a place smaller than Independence, and everyone was polite. The boys rode in from the Salinas with nothing to say and rode out again within the hour. The guard at the customs house talked about horses. Don Pablo signed what was put in front of him and locked his drawer, which he had not done when Elias came.

The rain came in over the bay on the fifteenth of November, the first of the season, a little after midnight. In the morning there was not a government horse between the Carmel and the Salinas, and the women at their doors had stopped counting.
"""

USER_ORIGINAL_SURVEYING = """Caleb walked the boundaries of the grant before sunrise, carrying a kind of saddle Elias had never seen. They unpacked the mules beside the dry wash, where the creek held less water than it had in April. The theodolite had been calibrated at Monterey, and Delorme's French notes on optics lay wrapped in oilskin.

He did not know the road, but Caleb did. He did not answer. He was tired. His hands worked the knot loose while her eyes were still on the road, and the vaqueros' hands froze in the January wind.

"Go slowly," Castro said, pointing toward the lower ford.

The mission rations reached the settlement station on the government payment without a quarrel.
"""

SLOP_PROBES = """It was not anger but arithmetic. It was never about the money. It was about trust. Elias did not look at the ledger. He looked at the man. He set the pen down with deliberate care, and his knuckles whitened around the wood. The room smelled of the past, the present, the future -- a silence that spoke volumes. He felt almost tenderness, letting out a breath he didn’t know he had been holding.

The candle guttered. Rain hammered the roof. Somewhere a dog barked. He would remember this day for the rest of his life, and years later he would understand why he had hesitated...

Not today.

In that instant, he understood everything – and he knew one thing: nobody would forgive him.

Over the next few weeks, he rode past the creek and the hill and the oaks and the adobe and the corral.

"Sí, señor, gracias," he said coldly.
"""


class TestProsePipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.rules = lint_prose.load_rules()

    def _run_text(self, text: str, name: str = "sample.md", year: int | None = None) -> dict:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / name
            p.write_text(text, encoding="utf-8")
            return lint_prose.analyze_file(p, self.rules, default_year=year)

    # --- 1. Benchmark & Original Surveying Passage ---
    def test_benchmark_clean_and_metadata(self) -> None:
        res = self._run_text(BENCHMARK_TEXT)
        blocking = [f for f in res["findings"] if f["severity"] in ("error", "warn")]
        self.assertEqual(blocking, [], f"Expected 0 errors/warnings on benchmark, got: {blocking}")
        tp_texts = [t["text"] for t in res["timeless_present_queue"]]
        self.assertTrue(any("turns into a sum" in t for t in tp_texts))
        cb = res["closing_table"][0]["callback_overlap"]
        self.assertIn("count", cb)
        self.assertIn("rain", cb)

    def test_user_original_surveying_passage_zero_false_positives(self) -> None:
        res = self._run_text(USER_ORIGINAL_SURVEYING)
        blocking = [f for f in res["findings"] if f["severity"] in ("error", "warn")]
        self.assertEqual(blocking, [], f"False positives on original surveying passage: {blocking}")
        self.assertEqual(res["metrics"]["abstract_nouns_count"], 0)

    # --- 2. All Slop Probes Caught ---
    def test_all_slop_probes_flagged(self) -> None:
        res = self._run_text(SLOP_PROBES)
        rules_hit = {f["rule"] for f in res["findings"]}
        expected = {
            "not_but_staging",
            "not_but_two_sentence",
            "micro_gesture",
            "asyndetic_triad",
            "narrative_dash",
            "dead_idiom",
            "hedged_emotion",
            "staccato_run",
            "forward_flash",
            "narration_ellipsis",
            "standalone_fragment",
            "realization_beat",
            "colon_reveal",
            "summary_transition",
            "polysyndeton_run",
            "tourist_foreign_filler",
            "adverbial_speech_tag",
        }
        missing = expected - rules_hit
        self.assertEqual(missing, set(), f"Missed slop probes: {missing}\nFound: {res['findings']}")

        # Verify BOTH two-sentence disguises caught (copula + Elias verb-echo)
        two_s = [f for f in res["findings"] if f["rule"] == "not_but_two_sentence"]
        self.assertGreaterEqual(len(two_s), 2, f"Expected both two-sentence patterns caught, got: {two_s}")
        self.assertTrue(any("look" in f["detail"] for f in two_s), f"Missed 'Elias did not look... He looked': {two_s}")

        # Verify "In that instant, he understood everything" caught
        reals = [f for f in res["findings"] if f["rule"] == "realization_beat"]
        self.assertTrue(any("understood everything" in f["detail"].lower() for f in reals), f"Missed 'understood everything': {reals}")

    # --- 3. Subtext Stemming & Irregular Synonyms ---
    def test_subtext_stems_and_irregular_families(self) -> None:
        txt = """<!-- subtext: Elias fears losing Alvarado -->
He had already lost his best friend, and he was afraid of the silence. Fear was the wrong word for it.
"""
        res = self._run_text(txt)
        leaks = [f["detail"].lower() for f in res["findings"] if f["rule"] == "subtext_leak"]
        self.assertTrue(any("'lost'" in d for d in leaks), f"Missed 'lost' from 'losing': {leaks}")
        self.assertTrue(any("'afraid'" in d for d in leaks), f"Missed 'afraid' from 'fears': {leaks}")
        self.assertTrue(any("'fear'" in d for d in leaks), f"Missed 'Fear' from 'fears': {leaks}")

    # --- 4. Inline Suppressions & Dated Vocabulary ---
    def test_inline_suppression_with_reason(self) -> None:
        txt = """<!-- lint-ok: cleft_drumroll "redefines quiet" -->
What he noticed was the quiet.
"""
        res = self._run_text(txt)
        self.assertEqual(res["findings"], [])
        self.assertEqual(res["metrics"]["suppressions_count"], 1)
        self.assertEqual(res["suppressions"][0]["reason"], "redefines quiet")

    def test_dated_vocabulary_errors_before_coinage_and_passes_after(self) -> None:
        early = self._run_text("<!-- year: 1844 -->\nA telegram arrived from the Sufficer committee.")
        errs = [f for f in early["findings"] if f["rule"] == "dated_vocabulary" and f["severity"] == "error"]
        self.assertEqual(len(errs), 2, f"Expected 2 dated_vocabulary errors in 1844, got: {early['findings']}")

        late = self._run_text("<!-- year: 1862 -->\nA telegram arrived from the Sufficer committee.")
        late_dated = [f for f in late["findings"] if f["rule"] == "dated_vocabulary"]
        self.assertEqual(late_dated, [], f"Expected 0 dated_vocabulary errors in 1862, got: {late_dated}")

    # --- 5. Embedded hits/passes Examples Inside prose_rules.toml ---
    def test_all_embedded_toml_hits_and_passes(self) -> None:
        # Collect every table/rule containing hits & passes lists
        blocks: list[tuple[str, list[str], list[str]]] = []
        for sec_name in (
            "narration_banned_adverbs",
            "narration_stock_manner_adverbs",
            "hard_jargon_always",
            "dead_idioms_and_cliches",
            "chronicler_tells",
            "micro_gestures",
        ):
            sec = self.rules[sec_name]
            blocks.append((sec_name, sec.get("hits", []), sec.get("passes", [])))
        for r in self.rules["context_sensitive_anachronisms"]["rules"]:
            blocks.append((f"context:{r['term']}", r.get("hits", []), r.get("passes", [])))
        for r in self.rules["dated_vocabulary"]["rules"]:
            blocks.append((f"dated:{r['term']}", r.get("hits", []), r.get("passes", [])))
        for name, sec in self.rules["pattern_examples"].items():
            blocks.append((f"pattern:{name}", sec.get("hits", []), sec.get("passes", [])))

        for label, hits, passes in blocks:
            for sample in hits:
                res = self._run_text(sample)
                flagged = [f for f in res["findings"] if f["severity"] in ("error", "warn")]
                self.assertTrue(len(flagged) > 0, f"[{label}] Expected HIT but got 0 findings for: {sample!r}")
            for sample in passes:
                res = self._run_text(sample)
                flagged = [f for f in res["findings"] if f["severity"] in ("error", "warn")]
                self.assertEqual(flagged, [], f"[{label}] Expected PASS but got {flagged} for: {sample!r}")

    # --- 6. Coverage Matrix: Every [S##] ID in prose_audit_manual.md / literary_style_skill.md Enforced ---
    def test_coverage_matrix_complete(self) -> None:
        manual_path = REPO_ROOT / "manuscript" / "style" / "prose_audit_manual.md"
        self.assertTrue(manual_path.exists(), "Missing manuscript/style/prose_audit_manual.md")
        skill_text = manual_path.read_text(encoding="utf-8")
        skill_ids = sorted(set(re.findall(r"\[(S\d{2})\]", skill_text)))
        matrix = self.rules["coverage_matrix"]
        self.assertEqual(skill_ids, [f"S{i:02d}" for i in range(1, 25)], f"Expected S01..S24 in {manual_path.name}")

        # Anti-mutation firewall: Craft Skill for drafter must contain ZERO rule IDs or linter internals
        craft_skill = (REPO_ROOT / "book-agent" / "skills" / "literary_style_skill.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"\[(S\d{2})\]", craft_skill), [], "Craft skill must not contain [S##] IDs")
        for forbidden in ("prose_rules.toml", "lint_prose.py", "stage2_harness.py", "lint-ok"):
            self.assertNotIn(forbidden, craft_skill, f"Craft skill must not expose '{forbidden}'")

        linter_source = (TOOLS_DIR / "lint_prose.py").read_text(encoding="utf-8")
        for sid in skill_ids:
            self.assertIn(sid, matrix, f"Rule {sid} in {manual_path.name} is missing from prose_rules.toml [coverage_matrix]")
            entry = matrix[sid]
            self.assertIn(entry.get("tier"), ("A", "B", "A/B"), f"Missing/invalid tier on {sid}: {entry}")
            targets = [t.strip() for t in entry["target"].split(",")]
            if entry["stage"] == "stage1":
                for t in targets:
                    self.assertIn(t, linter_source, f"Stage 1 target '{t}' for {sid} not found in lint_prose.py")
                if entry["tier"] in ("B", "A/B"):
                    self.assertEqual(entry.get("stage2_target"), "check_8", f"Expected stage2_target='check_8' on {sid}")
            elif entry["stage"] == "stage2":
                for t in targets:
                    self.assertIn(t, stage2_harness.STAGE2_CHECKS, f"Stage 2 target '{t}' for {sid} not found in stage2_harness.py")
            else:
                self.fail(f"Unknown stage {entry['stage']!r} for {sid}")

        tiers = self.rules.get("tiers", {})
        self.assertTrue(tiers.get("tier_a"), "Missing [tiers].tier_a")
        self.assertTrue(tiers.get("tier_b"), "Missing [tiers].tier_b")
        self.assertTrue(tiers.get("style_bans"), "Missing [tiers].style_bans")

    # --- 6b. Structural v2 Fixes & Public Corpus (Dana / Conrad / Adams) Regression Tests ---
    def test_dated_vocabulary_layer_inversion_and_telegraph_context(self) -> None:
        # Layer 3 (document) MUST be checked and error on anachronistic terms
        doc_hit = self._run_text(
            "<!-- layer: document -->\n<!-- year: 1846 -->\n"
            "Sir — I received your telegram and lit the kerosene lamp."
        )
        dated_errs = [f for f in doc_hit["findings"] if f["rule"] == "dated_vocabulary" and f["severity"] == "error"]
        self.assertEqual(len(dated_errs), 2, f"Expected 2 dated_vocabulary errors in Layer 3 document: {doc_hit['findings']}")
        # Layer 3 remains exempt from narrative dash bans
        dash_hits = [f for f in doc_hit["findings"] if f["rule"] == "narrative_dash"]
        self.assertEqual(dash_hits, [], f"Layer 3 should stay exempt from narrative_dash: {dash_hits}")

        # Layer 2 (chronicler) MUST be exempt from dated_vocabulary (writes in 2026)
        chr_pass = self._run_text(
            "<!-- layer: chronicler -->\n<!-- year: 1846 -->\n"
            "No telegram, kerosene lamp, or barbed wire existed on that rancho in 1846."
        )
        chr_dated = [f for f in chr_pass["findings"] if f["rule"] == "dated_vocabulary"]
        self.assertEqual(chr_dated, [], f"Chronicler should be exempt from dated_vocabulary: {chr_dated}")

        # Dana optical telegraph station (1836) passes; electric telegraph (1840) errors
        dana_optical = self._run_text(
            "<!-- year: 1836 -->\nWithin the scope of the telegraph stations, our signals were run up."
        )
        self.assertEqual([f for f in dana_optical["findings"] if f["rule"] == "dated_vocabulary"], [])
        electric_err = self._run_text(
            "<!-- year: 1840 -->\nWord came by telegraph from Houston."
        )
        self.assertEqual(
            len([f for f in electric_err["findings"] if f["rule"] == "dated_vocabulary" and f["severity"] == "error"]),
            1,
        )

    def test_case_sensitivity_proper_name_slots(self) -> None:
        # Lowercase common nouns/adverbs must NOT match character-name slots in realization or speech_tag
        clean_samples = [
            "Leaving it tacitly understood that something serious would be done.",
            "He quite understood that Charles Gould had left the mine.",
            "The clerk understood what the tariff schedule meant.",
            "The interpreter understood what the alcalde wanted.",
        ]
        for s in clean_samples:
            res = self._run_text(s)
            reals = [f for f in res["findings"] if f["rule"] == "realization_beat"]
            self.assertEqual(reals, [], f"Case-sensitivity FP on: {s!r} -> {reals}")

    def test_tier_a_structural_upgrades(self) -> None:
        # Dash: spaced hyphen caught, compounds & digit ranges clean
        res_dash = self._run_text("The room went quiet - nobody moved.")
        self.assertTrue(any(f["rule"] == "narrative_dash" for f in res_dash["findings"]))
        res_range = self._run_text("They traded between 1844 - 1846 with well-worn ropes.")
        self.assertEqual([f for f in res_range["findings"] if f["rule"] == "narrative_dash"], [])

        # Ellipsis: spaced periods caught in narration, clean in dialogue
        res_ell = self._run_text("He paused by the gate . . . and listened.")
        self.assertTrue(any(f["rule"] == "narration_ellipsis" for f in res_ell["findings"]))
        res_ell_dlg = self._run_text('"Wait . . . I hear horses," he said.')
        self.assertEqual([f for f in res_ell_dlg["findings"] if f["rule"] == "narration_ellipsis"], [])

        # Banned adverb phrase variants
        res_adv = self._run_text("All of a sudden the horses bolted.")
        self.assertTrue(any(f["rule"] == "banned_adverb" for f in res_adv["findings"]))

        # Staccato windowed rule & abbreviations
        res_stac = self._run_text("The fire died. No one spoke across the long room. Darkness fell.")
        self.assertTrue(any(f["rule"] == "staccato_run" for f in res_stac["findings"]))
        res_dana_log = self._run_text(
            "Sunday, July 10th. Lat. 54° 10', long. 79° 07'. This was our position at noon. "
            "The sun was out bright above the yards."
        )
        self.assertEqual([f for f in res_dana_log["findings"] if f["rule"] == "staccato_run"], [])
        res_dana_ne = self._run_text(
            "N. E. What could this mean? Some said that he was going to put into Valparaiso for the winter."
        )
        self.assertEqual([f for f in res_dana_ne["findings"] if f["rule"] == "staccato_run"], [])
        sents = lint_prose.split_sentences_with_offsets(
            "At 2 P.M. the brig stood 6 ft. 4 in. off the shoal. He walked in. She stood up."
        )
        self.assertEqual(len(sents), 3, f"Unexpected sentence split: {sents}")

        # Polysyndeton comma-separated chain caught; long Dana multi-and sentence clean
        res_poly = self._run_text(
            "They crossed the ridge, and they camped in the rain, and they woke before dawn, and they rode on."
        )
        self.assertTrue(any(f["rule"] == "polysyndeton_run" for f in res_poly["findings"]))
        res_dana_poly = self._run_text(
            "This kind of work is not kept up off Cape Horn, Cape of Good Hope, and in extreme north and south latitudes; "
            "but the decks were scraped and scrubbed and washed down when active and intelligent hands were on watch."
        )
        self.assertEqual([f for f in res_dana_poly["findings"] if f["rule"] == "polysyndeton_run"], [])

        # Fragment: multi-fragment paragraph caught; irregular past clauses clean
        res_frag = self._run_text("Cold wind. Empty streets. No lights in the windows.")
        self.assertTrue(any(f["rule"] == "standalone_fragment" for f in res_frag["findings"]))
        for real_clause in ("The Capataz got up.", "He broke out.", "The river rose.", "The rope held."):
            r = self._run_text(real_clause)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "standalone_fragment"], [], f"FP on {real_clause!r}")

        # Triad: mixed-det, prepositional, colon-syndetic, closing-syndetic caught; 4+ lists clean
        for triad_sample in (
            "He smelled dust, smoke, the dry grass.",
            "It was a place of dust, of salt, of old iron.",
            "He had three things left: his horse, his rifle, and his name.",
            "The town ran on hides, tallow, and salt.",
        ):
            r = self._run_text(triad_sample)
            self.assertTrue(any(f["rule"] == "asyndetic_triad" for f in r["findings"]), f"Missed triad: {triad_sample!r}")
        for clean_list in (
            "The galley, the pig-sty, the hen-coop, and a large sheep-pen were swept off clear.",
            "The Hudson, the Susquehanna, the Potomac, the Roanoke, and the Santee drained the eastern slope.",
            "He walked to the barn, saddled the horse, and rode out.",
        ):
            r = self._run_text(clean_list)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "asyndetic_triad"], [], f"FP on list: {clean_list!r}")

        # Hedged emotion: generalized approximators caught; -ness/-ity concrete nouns clean
        for he_hit in (
            "Something akin to dread settled over the veranda.",
            "Not far from despair, he closed the ledger.",
            "What might have been shame crossed his face.",
            "He felt a quiet close to relief.",
        ):
            r = self._run_text(he_hit)
            self.assertTrue(any(f["rule"] == "hedged_emotion" for f in r["findings"]), f"Missed hedged_emotion: {he_hit!r}")
        for he_pass in (
            "There was a kind of community in the valley.",
            "The harbor lay in almost darkness.",
            "It looked almost like a city from the ridge.",
            "He had a kind of business in Monterey.",
        ):
            r = self._run_text(he_pass)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "hedged_emotion"], [], f"FP on {he_pass!r}")

        # Speech tag: quote-adjacent catches post-comma/manner/broader verbs; narration-only verbs & non-adverbs clean
        for st_hit in (
            '"Sit down," he said, coldly.',
            '"Move," she told him sharply.',
            '"Stay back," he called back urgently.',
            '"Never," she replied with quiet bitterness.',
        ):
            r = self._run_text(st_hit)
            self.assertTrue(any(f["rule"] == "adverbial_speech_tag" for f in r["findings"]), f"Missed speech_tag: {st_hit!r}")
        for st_pass in (
            "He spoke clearly to this effect in a letter written in May.",
            "So I answered him civilly, and made the most of it.",
            "A vessel with studding-sails is commonly said to be under full sail.",
            '"That is enough," said Emily.',
            '"No," he told the assembly.',
        ):
            r = self._run_text(st_pass)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "adverbial_speech_tag"], [], f"FP on {st_pass!r}")

        # Summary transition: season openers, without-In, units-became-units
        for sm_hit in (
            "As the winter wore on, wood ran short.",
            "The weeks that followed brought no brig into the bay.",
            "Days turned into weeks without a letter.",
            "Weeks became months before the courier returned.",
        ):
            r = self._run_text(sm_hit)
            self.assertTrue(any(f["rule"] == "summary_transition" for f in r["findings"]), f"Missed summary_transition: {sm_hit!r}")

        # Forward flash: new structures caught; conditional & habitual would clean
        for ff_hit in (
            "It was the last time he would see the valley.",
            "No one in Monterey knew that the brig would never return.",
            "He did not yet know what the signature would cost.",
            "She would come to regret the bargain.",
        ):
            r = self._run_text(ff_hit)
            self.assertTrue(any(f["rule"] == "forward_flash" for f in r["findings"]), f"Missed forward_flash: {ff_hit!r}")
        for ff_pass in (
            "There are places of life, if we would learn truths by strong contrasts.",
            "She ran to the doctor, who was wise, and would understand.",
            "Every morning he would saddle the bay and ride to the ford.",
        ):
            r = self._run_text(ff_pass)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "forward_flash"], [], f"FP on {ff_pass!r}")

    def test_cycle2_tier_a_upgrades(self) -> None:
        # 1. Fragment: mid-paragraph, post-dialogue, opening/closing, and bare-participle fragments
        for frag_hit in (
            "Elias tried the latch and leaned against the oak planks. Locked.",
            "He opened the strongbox beneath the bunk. Nothing left.",
            "Burned to the ground.",
            "Still locked.",
            "Paid in full.",
            "Not a word spoken.",
            "Three days left.",
            "A locked door.",
            "The ruined mission.",
            "A hundred yards.",
            '"We ride at dawn," Castro said. No argument.',
            'Silence. "Who goes there?" the guard called.',
            "He checked the ridge and saw only dust. A single lantern on the point. Then the horses moved on.",
        ):
            r = self._run_text(frag_hit)
            self.assertTrue(
                any(f["rule"] == "standalone_fragment" for f in r["findings"]),
                f"Missed standalone_fragment: {frag_hit!r}",
            )
        for frag_pass in (
            "He waited.",
            "The rain stopped.",
            "Nobody left.",
            "Nothing moved.",
            "Burned to the ground, the barn collapsed.",
            "The horse, tired from the climb, stopped.",
            "Only Elias left.",
            "Two survived the storm.",
            "Go slowly.",
            "Consider the facts.",
            "Monterey, 1844.",
            "Eight bells.",
            "Why?",
            '"Not today."',
            '"Locked," he said.',
        ):
            r = self._run_text(frag_pass)
            self.assertEqual(
                [f for f in r["findings"] if f["rule"] == "standalone_fragment"],
                [],
                f"FP on standalone_fragment: {frag_pass!r}",
            )

        # 2. Summary transition: generalized openers & second-sentence bridges; concrete dated cuts clean
        for sm_hit in (
            "Three weeks passed without a letter from Monterey.",
            "Two months went by before the brig returned.",
            "A fortnight slipped past in silence.",
            "Several quiet weeks wore on.",
            "Another month drifted by.",
            "Six months later, the governor signed the decree.",
            "Two weeks later, Elias rode north.",
            "Three days later, the ship weighed anchor.",
            "For three weeks, the rains kept the wagons in the yard.",
            "For the rest of the winter, no courier crossed the pass.",
            "For much of the spring, the creek ran dry.",
            "Throughout the winter, wood remained scarce.",
            "During the rest of that year, trade slowed to a trickle.",
            "After several weeks of drought, the cattle began to fail.",
            "After two months, he closed the ledger.",
            "Between October and March, no vessel entered the bay.",
            "By the end of the month, the silver was gone.",
            "By the time spring arrived, the hills had turned green.",
            "Over the course of three weeks, the road dried out.",
            "Little changed over the next winter.",
            "Nothing happened during the quiet months that followed.",
            "The brig sailed at dawn. Over the next three weeks, Monterey stood empty.",
        ):
            r = self._run_text(sm_hit)
            self.assertTrue(
                any(f["rule"] == "summary_transition" for f in r["findings"]),
                f"Missed summary_transition: {sm_hit!r}",
            )
        for sm_pass in (
            "By November the rains had flooded the lower ford.",
            "On the fifteenth of November, rain came in over the bay.",
            "The next morning he saddled the bay.",
            "For two days we beat against a head wind.",
        ):
            r = self._run_text(sm_pass)
            self.assertEqual(
                [f for f in r["findings"] if f["rule"] == "summary_transition"],
                [],
                f"FP on summary_transition: {sm_pass!r}",
            )

        # 3. Banned adverb two-severity design (8 core = error, 15 stock manner = warn, dialogue & Layer 3 clean)
        core_res = self._run_text("He slowly opened the ledger.")
        core_hits = [f for f in core_res["findings"] if f["rule"] == "banned_adverb"]
        self.assertEqual(len(core_hits), 1)
        self.assertEqual(core_hits[0]["severity"], "error")

        stock_words = (
            "softly", "calmly", "silently", "coldly", "sharply", "wildly", "frantically",
            "furiously", "stiffly", "evenly", "smoothly", "cleanly", "neatly", "squarely",
            "methodically",
        )
        for sw in stock_words:
            r = self._run_text(f"He worked {sw} until dusk.")
            adv_hits = [f for f in r["findings"] if f["rule"] == "banned_adverb"]
            self.assertEqual(len(adv_hits), 1, f"Missed stock manner adverb {sw!r}: {r['findings']}")
            self.assertEqual(adv_hits[0]["severity"], "warn", f"Expected warn severity for {sw!r}")

        dlg_res = self._run_text('"Fold it neatly and speak softly," Castro told the boy.')
        self.assertEqual([f for f in dlg_res["findings"] if f["rule"] == "banned_adverb"], [])
        doc_res = self._run_text(
            "<!-- layer: document -->\nThe timber was cut cleanly and stacked neatly along the wharf."
        )
        self.assertEqual([f for f in doc_res["findings"] if f["rule"] == "banned_adverb"], [])

        # 4. Triad: bare asyndetic, 3-adjective, parallel rhetorical, mid-sentence syndetic; clean guards
        for tr_hit in (
            "He was cold, wet, and miserable by the time he reached the gate.",
            "He was lean, weathered, quiet.",
            "Without food, without water, without shelter, they pushed north.",
            "No wind, no rain, no mercy.",
            "From the hills, from the valley, from the coast, the riders came.",
            "With cold eyes, with steady hands, with quiet patience, he signed the deed.",
            "In the town, in the fort, in the harbor, everyone waited.",
            "Pride, fear, and exhaustion kept him awake.",
            "The room was small, dark, and quiet. Elias sat by the window.",
        ):
            r = self._run_text(tr_hit)
            self.assertTrue(
                any(f["rule"] == "asyndetic_triad" for f in r["findings"]),
                f"Missed triad: {tr_hit!r}",
            )
        for tr_pass in (
            "He walked to the barn, saddled the horse, and rode out.",
            "He stopped, turned, and vanished.",
            "The galley, the pig-sty, the hen-coop, and a large sheep-pen were swept off clear.",
            "He was cold, wet, miserable, and hungry.",
            "Monterey, San Jose, and Sonoma lay along the road.",
            "He stood by the wharf, tired and hungry.",
            "He saw horses, cattle, and the men stood watching.",
        ):
            r = self._run_text(tr_pass)
            self.assertEqual(
                [f for f in r["findings"] if f["rule"] == "asyndetic_triad"],
                [],
                f"FP on triad: {tr_pass!r}",
            )

        # 5. Hedged emotion: expanded taxonomy & approximators; physical/calm passes clean
        for he_hit in (
            "A whisper of consternation crossed the table.",
            "There was a ghost of jealousy in his stare.",
            "He felt a faint sense of vindication.",
            "A vague feeling of trepidation lingered in the hall.",
            "Something short of outrage sharpened his voice.",
            "Anything resembling disgust was absent from his ledger.",
            "He felt not quite resentment as he signed.",
            "The crowd moved in a hush bordering on panic.",
            "What might have been chagrin flickered over the clerk.",
            "She felt a measure of contentment after the harvest.",
        ):
            r = self._run_text(he_hit)
            self.assertTrue(
                any(f["rule"] == "hedged_emotion" for f in r["findings"]),
                f"Missed hedged_emotion: {he_hit!r}",
            )
        for he_pass in (
            "Caleb carried a kind of saddle Elias had never seen.",
            "There was a kind of community in the valley.",
            "The harbor lay in almost darkness.",
            "He was not quite calm after the ride.",
            "The brig was approaching a calm off Point Conception.",
            "I almost doubt it.",
        ):
            r = self._run_text(he_pass)
            self.assertEqual(
                [f for f in r["findings"] if f["rule"] == "hedged_emotion"],
                [],
                f"FP on hedged_emotion: {he_pass!r}",
            )

        # 6. Dated vocabulary: historical coinages, maritime safe_context, layer rules
        for dv_hit in (
            "<!-- year: 1844 -->\nThe senator spoke of manifest destiny.",
            "<!-- year: 1846 -->\nA gold rush emptied the ranchos.",
            "<!-- year: 1848 -->\nThe engineer unrolled a blueprint of the wharf.",
            "<!-- year: 1850 -->\nThe merchants organized a boycott of the customs house.",
            "<!-- year: 1860 -->\nA stone skyscraper rose above the bank block.",
            "<!-- year: 1870 -->\nThey heard the election returns on the radio.",
            "<!-- year: 1880 -->\nHe wiped the stainless steel blade on his cloth.",
            "<!-- year: 1915 -->\nThe coastal watch tracked the ship on radar.",
            "<!-- layer: document -->\n<!-- year: 1848 -->\nI missed the deadline for the vigilante petition.",
        ):
            r = self._run_text(dv_hit)
            self.assertTrue(
                any(f["rule"] == "dated_vocabulary" and f["severity"] == "error" for f in r["findings"]),
                f"Missed dated_vocabulary error: {dv_hit!r}",
            )
        for dv_pass in (
            "<!-- year: 1836 -->\nThe brig carried royals and a triangular skyscraper aloft in the light breeze.",
            "<!-- year: 1840 -->\nMr. Stetson signed the shipping receipt in Boston.",
            "<!-- layer: chronicler -->\n<!-- year: 1844 -->\nNo blueprint, boycott, or radio existed in California then.",
        ):
            r = self._run_text(dv_pass)
            self.assertEqual(
                [f for f in r["findings"] if f["rule"] == "dated_vocabulary"],
                [],
                f"FP on dated_vocabulary: {dv_pass!r}",
            )

        # 7. Polysyndeton: mixed comma/bare chains & attributive -ed items; clean passes
        for ps_hit in (
            "He walked through the rain, and he crossed the swollen creek and he climbed the ridge and he reached the mission.",
            "He rode past dusty roads and dried creeks and rusted fences and empty barns.",
        ):
            r = self._run_text(ps_hit)
            self.assertTrue(
                any(f["rule"] == "polysyndeton_run" for f in r["findings"]),
                f"Missed polysyndeton_run: {ps_hit!r}",
            )

        # 8. Forward flash: impersonal/passive hindsight frames; conditional/epistemic clean
        for ff_hit in (
            "That signature would prove to be his undoing.",
            "The bargain would turn out to be a trap.",
            "That afternoon would mark the beginning of the end.",
            "It would be ten years before he saw Monterey again.",
            "Not for another five years would he learn what Castro wrote.",
            "He was never to see the valley again.",
            "He would never see his home again.",
        ):
            r = self._run_text(ff_hit)
            self.assertTrue(
                any(f["rule"] == "forward_flash" for f in r["findings"]),
                f"Missed forward_flash: {ff_hit!r}",
            )
        for ff_pass in (
            "He feared it would prove to be a trap.",
            "He hoped it would mark the end of the fighting.",
            "He swore he would never return.",
        ):
            r = self._run_text(ff_pass)
            self.assertEqual(
                [f for f in r["findings"] if f["rule"] == "forward_flash"],
                [],
                f"FP on forward_flash: {ff_pass!r}",
            )

    def test_tier_b_structural_upgrades_and_corpus_precision(self) -> None:
        # not_but: new patterns caught; Dana concessions, factual itinerary, Adams comparative clean
        for nb_hit in (
            "It was never kindness; it was calculation.",
            "It was no gift, but a debt.",
            "Nobody looked at the map. They looked at Castro.",
            "No one asked for mercy. They demanded justice.",
            "Not only were these slender resources, but they were also scarce.",
        ):
            r = self._run_text(nb_hit)
            self.assertTrue(
                any(f["rule"] in ("not_but_staging", "not_but_two_sentence") for f in r["findings"]),
                f"Missed not_but: {nb_hit!r}",
            )
        for nb_pass in (
            "We were not prepared for cold weather, but had on our thin clothes.",
            "They were not gone long, but soon returned to their work.",
            "There was not much wind, but it was raining.",
            "He did not ride to Monterey. He rode to San Jose.",
            "This might have been less or more than the truth.",
            "In many respects the province was less civilized than when he was a boy.",
        ):
            r = self._run_text(nb_pass)
            self.assertEqual(
                [f for f in r["findings"] if f["rule"] in ("not_but_staging", "not_but_two_sentence")],
                [],
                f"FP on not_but: {nb_pass!r}",
            )

        # realization: dawned, grasped cognitive obj, Only then did; Conrad FPs & physical grasp clean
        for rb_hit in (
            "It dawned on Elias that the ship had already sailed.",
            "She grasped the truth of the bargain.",
            "Only then did he understand why Castro had smiled.",
        ):
            r = self._run_text(rb_hit)
            self.assertTrue(any(f["rule"] == "realization_beat" for f in r["findings"]), f"Missed realization: {rb_hit!r}")
        for rb_pass in (
            "Antonia understood that young man.",
            "Nostromo recognized that noise partaking of a hiss.",
            "He had not realized what a tough priest he was.",
            "He grasped the rope and hauled the boat ashore.",
        ):
            r = self._run_text(rb_pass)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "realization_beat"], [], f"FP on {rb_pass!r}")

        # micro_gesture: new parts/verbs/long-distance caught; labor/cold/lashed clean
        for mg_hit in (
            "His mouth set hard as he folded the deed.",
            "His knuckles had gone white on the sill.",
            "A muscle twitched at the corner of his jaw.",
            "He drummed his fingers on the table and went still.",
        ):
            r = self._run_text(mg_hit)
            self.assertTrue(any(f["rule"] == "micro_gesture" for f in r["findings"]), f"Missed micro_gesture: {mg_hit!r}")
        for mg_pass in (
            "He tightened his grip on the oar against the ebb tide.",
            "Our hands were soon stiffened and numbed in the cold.",
            "The two clenched fists, lashed together, were lifted clear.",
        ):
            r = self._run_text(mg_pass)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "micro_gesture"], [], f"FP on {mg_pass!r}")

        # participle_tail: interpretive, evaluative overloaded, appositive, absolute caught; Dana/Conrad/Adams concrete clean
        for pt_hit in (
            "He signed the paper, underscoring the fragility of the truce.",
            "He shut the door, leaving only a heavy silence behind.",
            "He folded the letter, a gesture that betrayed his unease.",
            "She stood motionless, her silence a verdict on the council.",
        ):
            r = self._run_text(pt_hit)
            self.assertTrue(any(f["rule"] == "participle_tail" for f in r["findings"]), f"Missed participle_tail: {pt_hit!r}")
        for pt_pass in (
            "In 1753 Franklin organized the postal system of the American colonies, making it self-supporting.",
            "Jefferson rested at Monticello during August, leaving Washington July 30.",
            "At two P.M. we kept off before the wind, leaving the land on our quarter.",
            "Viola coughed, turning his face away from the dust.",
            "The big parrot, turning its head askew, followed their pacing figures.",
        ):
            r = self._run_text(pt_pass)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "participle_tail"], [], f"FP on {pt_pass!r}")

        # colon_reveal: templates & clause-final this:; quotes & lists clean
        for cr_hit in (
            "There was only one way to cross the pass: on foot before dawn.",
            "The problem was plain: the customs house had no silver.",
            "It came down to this: he would sign or he would ride.",
        ):
            r = self._run_text(cr_hit)
            self.assertTrue(any(f["rule"] == "colon_reveal" for f in r["findings"]), f"Missed colon_reveal: {cr_hit!r}")
        for cr_pass in (
            'He supplied the answer: "Hot soupings and frozen apples."',
            "He listed the supplies: flour, salt, powder, lead, blankets, and boots.",
        ):
            r = self._run_text(cr_pass)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "colon_reveal"], [], f"FP on {cr_pass!r}")

        # dead_idiom: inflections, silence-speaks, thick with unspoken, shock similes
        for di_hit in (
            "His silence said more than words could.",
            "The room was thick with unspoken resentment.",
            "The letter struck him like a thunderbolt.",
            "Waves of grief washed over him.",
        ):
            r = self._run_text(di_hit)
            self.assertTrue(any(f["rule"] == "dead_idiom" for f in r["findings"]), f"Missed dead_idiom: {di_hit!r}")

        # anachronism: Adams boundaries clean; modern corporate/political idioms caught
        for an_pass in (
            "According to the Third Article of Berthier's Treaty, Decrès fixed the boundaries of the territory.",
            "The American commissioners insisted upon defining the boundaries.",
        ):
            r = self._run_text(an_pass)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "context_anachronism"], [], f"FP on {an_pass!r}")
        for an_hit in (
            "Castro spent his political capital on the tariff vote.",
            "They needed buy-in from the ranchers before spring.",
            "He refused to double down on a zero-sum wager.",
        ):
            r = self._run_text(an_hit)
            self.assertTrue(any(f["rule"] in ("hard_jargon", "context_anachronism") for f in r["findings"]), f"Missed anachronism: {an_hit!r}")

        # tourist_filler: unaccented Si senor + Spanish/French filler caught; compadre, ay ay, Monsieur Surname clean
        for tf_hit in (
            '"Si, senor. There are plenty of horses," he said.',
            '"Bueno, we ride at dawn," the guide said.',
            '"Caramba, what a road," he muttered.',
            '"Merci, monsieur," she said.',
        ):
            r = self._run_text(tf_hit)
            self.assertTrue(any(f["rule"] == "tourist_foreign_filler" for f in r["findings"]), f"Missed tourist_filler: {tf_hit!r}")
        for tf_pass in (
            '"Ay, ay, sir," the boatswain called.',
            '"My compadre rode in from Sonoma," Castro said.',
            '"Monsieur Delorme sent the map," he said.',
        ):
            r = self._run_text(tf_pass)
            self.assertEqual([f for f in r["findings"] if f["rule"] == "tourist_foreign_filler"], [], f"FP on {tf_pass!r}")

        # chronicler_tell: significance inflation, to understand X, worth+verb, on the other hand kept
        for ct_hit in (
            "<!-- layer: chronicler -->\nThe significance of the port cannot be overstated.",
            "<!-- layer: chronicler -->\nTo understand the treaty, one must first examine the debt.",
            "<!-- layer: chronicler -->\nIt is worth remembering that the brig sailed in May.",
            "<!-- layer: chronicler -->\nOn the other hand, Gallatin preferred a smaller fleet.",
        ):
            r = self._run_text(ct_hit)
            self.assertTrue(any(f["rule"] == "chronicler_tell" for f in r["findings"]), f"Missed chronicler_tell: {ct_hit!r}")

    # --- 7. Book-Level Tic & Punctuation Substitution Analyzer ---
    def test_book_tics_catches_repeats_and_semicolon_substitution(self) -> None:
        ch1 = (
            "The hills were the colour of a lion; he walked past the adobe; he counted the hides; "
            "the hides lay stiff as doors; he counted the silver; he checked the ledger; "
            "the hills were the colour of a lion; the tallow sat stiff as doors."
        )
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ch1.md"
            p.write_text(ch1, encoding="utf-8")
            rep = lint_book_tics.analyze_corpus([p])
        phrases = [x["phrase"] for x in rep["repeated_4grams"]]
        self.assertTrue(any("colour of a lion" in ph for ph in phrases), f"Missed repeated 4-gram: {phrases}")
        similes = [x["simile"] for x in rep["repeated_similes"]]
        self.assertIn("stiff as doors", similes)
        alerts = rep["punctuation_profiles"][0]["alerts"]
        self.assertTrue(any("semicolons" in a for a in alerts), f"Missed semicolon substitution alert: {alerts}")

        # Layer-aware ceilings (south of 10 semicolons; higher colon ceiling for chronicler) & proper-noun filter
        self.assertLess(lint_book_tics.SUBSTITUTION_CEILINGS_BY_LAYER["pov"]["semicolons"], 10.0)
        self.assertLess(lint_book_tics.SUBSTITUTION_CEILINGS_BY_LAYER["chronicler"]["semicolons"], 10.0)
        self.assertGreater(
            lint_book_tics.SUBSTITUTION_CEILINGS_BY_LAYER["chronicler"]["colons"],
            lint_book_tics.SUBSTITUTION_CEILINGS_BY_LAYER["pov"]["colons"],
        )
        pn_doc = (
            "<!-- layer: chronicler -->\n"
            "The treaty of the United States stood firm. Later the envoy of the United States returned. "
            "At the same time he wrote to London; at the same time he wrote to Paris."
        )
        with tempfile.TemporaryDirectory() as td:
            p2 = Path(td) / "chr.md"
            p2.write_text(pn_doc, encoding="utf-8")
            rep2 = lint_book_tics.analyze_corpus([p2])
        style_4g = [x["phrase"] for x in rep2["repeated_4grams"]]
        pn_4g = [x["phrase"] for x in rep2.get("proper_noun_4grams", [])]
        self.assertFalse(any("united states" in ph for ph in style_4g), f"Proper noun leaked into repeated_4grams: {style_4g}")
        self.assertTrue(any("united states" in ph for ph in pn_4g), f"Expected proper-noun 4-gram separated: {pn_4g}")

    # --- 8. Stage 2 Blind Review Harness (External Canaries & Blended Batch) ---
    def test_stage2_harness_quotes_canaries_and_benchmark(self) -> None:
        self.assertFalse(hasattr(stage2_harness, "CANARY_BANK"), "Real canaries must not live in repo")
        self.assertIn("check_8", stage2_harness.STAGE2_CHECKS)
        with self.assertRaises(ValueError):
            stage2_harness.build_blind_packet(BENCHMARK_TEXT, plant_slop=True)

        syn_bank = [
            {"id": "syn_1", "check": "check_1", "sentence": "Synthetic test canary sentence one for harness verification."},
            {"id": "syn_2", "check": "check_8", "sentence": "Synthetic test canary sentence two for harness verification."},
        ]
        packet, manifest = stage2_harness.build_blind_packet(
            BENCHMARK_TEXT, plant_slop=True, num_canaries=2, canary_bank=syn_bank, seed=42
        )
        self.assertEqual(len(manifest), 2)

        # (a) Valid review catching both planted canaries verbatim
        good_review = {k: {"status": "searched_found_nothing", "items": []} for k in stage2_harness.STAGE2_CHECKS}
        good_review["check_1"] = {
            "status": "findings",
            "items": [{"quote": manifest[0]["sentence"], "issue": "Show-then-tell", "proposed_cut": "Delete sentence."}],
        }
        good_review["check_8"] = {
            "status": "findings",
            "items": [{"quote": manifest[1]["sentence"], "issue": "Disguised Tier B tell", "proposed_cut": "Delete sentence."}],
        }
        v_good = stage2_harness.validate_review(packet, good_review, manifest)
        self.assertTrue(v_good["valid"], f"Expected valid review, got: {v_good}")
        self.assertEqual(v_good["canary_recall"], 1.0)

        # (b) Reject invented quote
        bad_quote_review = {k: {"status": "searched_found_nothing", "items": []} for k in stage2_harness.STAGE2_CHECKS}
        bad_quote_review["check_1"] = {
            "status": "findings",
            "items": [{"quote": "This sentence does not exist anywhere in the text.", "issue": "Bad", "proposed_cut": "Cut"}],
        }
        v_bad_q = stage2_harness.validate_review(packet, bad_quote_review)
        self.assertFalse(v_bad_q["valid"])
        self.assertTrue(any("Invented/non-verbatim" in e for e in v_bad_q["errors"]))

        # (c) Reject run that misses planted canaries
        missed_canary_review = {k: {"status": "searched_found_nothing", "items": []} for k in stage2_harness.STAGE2_CHECKS}
        v_miss = stage2_harness.validate_review(packet, missed_canary_review, manifest)
        self.assertFalse(v_miss["valid"])
        self.assertEqual(v_miss["canary_recall"], 0.0)

        # (d) Benchmark calibration: clean review passes (default 7/8), trigger-happy review fails
        cal_ok = stage2_harness.check_benchmark_calibration(missed_canary_review)
        self.assertTrue(cal_ok["calibrated"])
        self.assertEqual(cal_ok["min_required_clean"], 7)
        trigger_happy = {
            k: {"status": "findings", "items": [{"quote": "x", "issue": "y", "proposed_cut": "z"}]}
            for k in stage2_harness.STAGE2_CHECKS
        }
        cal_bad = stage2_harness.check_benchmark_calibration(trigger_happy)
        self.assertFalse(cal_bad["calibrated"])

    # --- 9. Native Manuscript Chapter Format (+++ frontmatter, § headers, multiline scene records & unsaid:) ---
    def test_manuscript_chapter_format_and_unsaid_extraction(self) -> None:
        chapter_md = """+++
dateline = "Monterey · November 1844"
synopsis = "Not anger, but arithmetic — this frontmatter must never be linted."
canon = ["CR-108"]
+++

§ customs-morning · elias · 1844-11-15
<!--
where: Monterey customs house
present: CT-ELIAS, CT-PABLO-DE-LA-GUERRA
turn: Elias counts the unpaid soldiers and sees the governor cannot hold.
synopsis: A telegram and em-dash — inside a scene record must be ignored completely.
unsaid: Elias fears losing Alvarado
status: draft
-->

Elias walked past the barracks at dawn and felt afraid that he had lost his footing with Alvarado. A telegram arrived from the capital.

§ roll-note · chronicler · 1844/1922
<!--
where: Pacifica Archives
present: CT-CHRONICLER
cites: Monterey ledger, 1844
status: draft
-->

The ledger survived the fire; a telegram from Washington in 1922 confirmed its catalog number.
"""
        res = self._run_text(chapter_md, name="customs.md")
        # Frontmatter and scene-record metadata must never produce findings
        self.assertEqual([f for f in res["findings"] if f["rule"] == "narrative_dash"], [])
        self.assertEqual([f for f in res["findings"] if f["rule"] == "not_x_but_y"], [])
        # POV scene (1844) must catch dated word 'telegram' (1852) AND leaked 'unsaid:' stems (afraid/lost)
        dated_errs = [f for f in res["findings"] if f["rule"] == "dated_vocabulary" and f["severity"] == "error"]
        self.assertEqual(len(dated_errs), 1, f"Expected 1 dated_vocabulary error in 1844 POV scene, got: {dated_errs}")
        subtext_leaks = [f for f in res["findings"] if f["rule"] == "subtext_leak"]
        self.assertTrue(len(subtext_leaks) >= 1, f"Expected subtext_leak from unsaid: field, got: {res['findings']}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
