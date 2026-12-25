"""Tests for tools/chronicler.py: the finding aid, the cards, the packet and the audit."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import chronicler  # noqa: E402

STRUCTURE = """title = "Test"
[[book]]
id = "b"
title = "B"
synopsis = "A book."
  [[book.movement]]
  id = "m"
  synopsis = "A movement."
  sections = ["sec"]
"""
SECTION = """title = "Sec"
synopsis = "s"
turn = "t"
chapters = ["one"]
"""
CHAPTER = """+++
dateline = "Somewhere · 1837"
synopsis = "s"
turn = "t"
mode = "mixed"
mode_note = "m"
+++

§ crossing · elias · 1837-06
<!--
where: the Arkansas
present: CT-ELIAS
turn: he drowns
synopsis: the crossing
reveals: economy: one note
status: drafted
-->

His father had been counting days. The river was up.

§ note · chronicler · 1836/1837
<!--
where: the archive
present: CT-CHRONICLER
turn: the sources part
synopsis: the note
reveals: economy: the Panic
cites: Reuben's note; the sheriff's return; a ledger nobody has catalogued
target: 220
status: drafted
-->

Reuben's note survives, in the outfitter's papers. It may have been signed in June 1836.

That is where the sources part. The sheriff's return says "a chimney fire on a windy afternoon." I cannot choose. In 1901 a grandson told a paper otherwise, and we may never know.

In fact the land cost $200.

§ after · elias · 1837-10
<!--
where: the lane
present: CT-ELIAS
turn: t
synopsis: s
reveals: character: c
status: stub
-->
"""
AID = """[[doc]]
id = "reuben-note"
title = "Reuben Thorne's note"
aliases = ["Reuben's note"]
kind = "workaday"
standing = "in-world"
agenda = "a loan"
says = "the loan"

[[doc]]
id = "sheriffs-return"
title = "the sheriff's return"
kind = "court"
standing = "in-world"
says = "a chimney fire"

[[doc.quote]]
text = "a chimney fire on a windy afternoon"
first = "one.md, note"

[[doc]]
id = "carson-account"
title = "Carson's dictated account"
kind = "memoir"
standing = "analogue"
creator = "Christopher Carson, dictating"
says = "s"

[[silence]]
id = "fire"
question = "Who set the fire?"
canon = "L189"
witnesses = ["sheriffs-return"]
"""
CARDS = """[card.note]
job = "forensic"
question = "Why do the witnesses disagree?"
lens = "opposing-forces"
foil = "f"
docs = ["reuben-note", "sheriffs-return", "carson-account"]
collision = "c"
limit = "l"
stops_on = "s"
exemplars = ["crossing"]
"""
VOICES = {
    "elias": 'name = "Elias"\nlayer = "pov"\n',
    "chronicler": 'name = "The Chronicler"\nlayer = "chronicler"\nprofile = "First person."\n',
}
CRAFT = "# Craft\n\n## 3. Drafting\n\nHang on.\n\n## 4. Moves\n\nStart from the paper.\n\n## 6. Review\n\nr\n"


def build(aid=AID, cards=CARDS, chapter=CHAPTER):
    d = Path(tempfile.mkdtemp())
    (d / "structure.toml").write_text(STRUCTURE, encoding="utf-8")
    sec = d / "sections" / "sec"
    sec.mkdir(parents=True)
    (sec / "section.toml").write_text(SECTION, encoding="utf-8")
    (sec / "one.md").write_text(chapter, encoding="utf-8")
    if cards is not None:
        (sec / "chronicler.toml").write_text(cards, encoding="utf-8")
    (d / "archive").mkdir()
    (d / "archive" / "finding_aid.toml").write_text(aid, encoding="utf-8")
    (d / "style" / "voices").mkdir(parents=True)
    for k, v in VOICES.items():
        (d / "style" / "voices" / f"{k}.toml").write_text(v, encoding="utf-8")
    (d / "style" / "chronicler_craft.md").write_text(CRAFT, encoding="utf-8")
    return chronicler.Book(d)


class AidTest(unittest.TestCase):
    def test_loads_and_validates(self):
        book = build()
        self.assertEqual(set(book.aid["docs"]), {"reuben-note", "sheriffs-return", "carson-account"})
        msgs = [m for _, w, m in book.findings]
        self.assertIn("an analogue says how Pacifica's text differs ('differs')", msgs)

    def test_bad_entries(self):
        book = build(aid='[[doc]]\nid = "Bad Id"\n\n[[doc]]\nid = "x"\nkind = "poem"\nstanding = "real"\ntitle = "X"\n'
                         '\n[[silence]]\nid = "s"\nquestion = "q"\ncanon = "c"\nwitnesses = ["nope"]\n')
        msgs = [m for lvl, _, m in book.findings if lvl == "error"]
        self.assertIn("id missing or not a slug", msgs)
        self.assertTrue(any(m.startswith("kind 'poem'") for m in msgs))
        self.assertIn("witness 'nope' is not in the finding aid", msgs)

    def test_clause_matching(self):
        docs = build().aid["docs"]
        self.assertEqual(chronicler.match_clause("Reuben's note, in the outfitter's papers", docs), ["reuben-note"])
        self.assertEqual(chronicler.match_clause("the sheriff’s return", docs), ["sheriffs-return"])
        self.assertEqual(chronicler.match_clause("a ledger nobody has catalogued", docs), [])


class CardsTest(unittest.TestCase):
    def test_budget_and_agenda_and_exemplar(self):
        book = build()
        findings = []
        chronicler.check_cards(book, book.section("sec"), findings)
        msgs = " | ".join(m for _, _, m in findings)
        self.assertIn("3 papers in play for a 220-word target", msgs)
        self.assertIn("'sheriffs-return' is in play but its agenda is not researched", msgs)
        self.assertIn("exemplar 'crossing' is not a Chronicler scene", msgs)

    def test_missing_card_and_unknown_paper(self):
        book = build(cards='[card.note]\njob = "compression"\ndocs = ["nope"]\n\n[card.ghost]\njob = "essay"\n')
        findings = []
        chronicler.check_cards(book, book.section("sec"), findings)
        errs = [m for lvl, _, m in findings if lvl == "error"]
        self.assertIn("docs: 'nope' is not in the finding aid", errs)
        self.assertIn("card 'ghost' has no Chronicler scene in this section", errs)
        book = build(cards=None)
        findings = []
        chronicler.check_cards(book, book.section("sec"), findings)
        self.assertEqual([m for _, _, m in findings], ["no card (PROCEDURE.md, Stage 2)"])


class PacketTest(unittest.TestCase):
    def test_packet_holds_the_parts(self):
        book = build()
        sec = book.section("sec")
        scene = book.scene("note")
        text = chronicler.build_packet(book, sec, scene)
        self.assertIn("## 2. The card", text)
        self.assertIn("### Reuben Thorne's note (`reuben-note`)", text)
        self.assertIn('**printed wording:** "a chimney fire on a windy afternoon"', text)
        self.assertIn("Silence `fire`", text)
        self.assertIn("His father had been counting days.", text)  # the text before
        self.assertIn("not drafted", text)  # the scene after is a stub
        self.assertIn("### 4. Moves", text)  # the method, headings demoted
        self.assertNotIn("6. Review", text)

    def test_packet_names_an_undrafted_scene_before(self):
        stub = ("§ gap · elias · 1836\n<!--\nwhere: w\npresent: CT-ELIAS\nturn: t\nsynopsis: the missing hour\n"
                "reveals: character: c\nstatus: stub\n-->\n\n")
        book = build(chapter=CHAPTER.replace("§ note · chronicler", stub + "§ note · chronicler"))
        text = chronicler.build_packet(book, book.section("sec"), book.scene("note"))
        self.assertIn("gap · elias, NOT DRAFTED YET", text)
        self.assertIn("synopsis: the missing hour", text)


class AuditTest(unittest.TestCase):
    def test_audit_lists_what_a_referee_reads(self):
        book = build()
        out = "\n".join(chronicler.audit_scene(book, book.scene("note"), {"docs": ["reuben-note"]}))
        self.assertIn("after: _The river was up._", out)
        self.assertIn("opens: **Reuben's note survives, in the outfitter's papers.**", out)
        self.assertIn("**Guesses:** 1", out)
        self.assertIn("**First person plural:** 1", out)
        self.assertIn("**Words that shout:** 1", out)
        self.assertIn("catalogued (`sheriffs-return`)", out)
        self.assertIn("named but not on the card: sheriffs-return", out)
        self.assertIn("Years outside the scene's span 1836/1837:** 1", out)
        self.assertIn("In fact the land cost $200.", out)

    def test_dictated_maker(self):
        ch = CHAPTER.replace("I cannot choose.", "Carson later wrote that he asked no questions.")
        book = build(chapter=ch)
        out = "\n".join(chronicler.audit_scene(book, book.scene("note"), {}))
        self.assertIn("a maker who dictated is said to write", out)

    def test_sentences_keep_initials(self):
        self.assertEqual(chronicler.sentences("John C. Frémont came. He left."), ["John C. Frémont came.", "He left."])


class SurnameTest(unittest.TestCase):
    def test_bare_surnames(self):
        bad = "As an earnest of it, at Thorne's asking, he sent an order. But Vance stayed."
        self.assertEqual(len(chronicler.bare_surnames(bad)), 2)
        good = ('There stand Castro, Alvarado, Hartnell and Thorne. Elias Thorne wrote it, and Caleb Vance. '
                'The sheriff came out to the Thorne place, and the Thornes had creditors. '
                'He says "I perceive that Thorne has made use of me." It was issued to *Thorne, natural*.\n> Thorne asked.')
        self.assertEqual(chronicler.bare_surnames(good), [])

    def test_other_families(self):
        self.assertEqual(len(chronicler.bare_surnames("That year Kuroda sailed. Pruett had the inland command. Silas Thorne asked.")), 3)
        self.assertEqual(chronicler.bare_surnames(
            "Kuroda Kiyoshi sailed, and Silas Pruett did not. Abigail Merritt wrote to Uehara Hisa."), [])


class ReadingAidsTest(unittest.TestCase):
    TARGETS = {"share_sent_over_40w_%": [12, 15], "sent_len_mean": [21, 26]}

    def test_rhythm_flags_a_long_opener_and_back_to_back(self):
        long = "Word " + " ".join(["word"] * 41) + "."
        text = f"{long} {long} Short one.\n\nA plain second paragraph here."
        out = "\n".join(chronicler.rhythm(text, self.TARGETS))
        self.assertIn("4 sentences", out)
        self.assertIn("over 40 words 50% (band 12-15%)", out)
        self.assertIn("paragraph 1 opens on a 42-word sentence", out)
        self.assertIn("paragraph 1 has two long sentences back to back", out)

    def test_second_sentence_ing_runs(self):
        text = ("He came. Keeping the ledger, he wrote.\n\nShe went. Serving the court, she read.\n\n"
                "They stayed. During the winter, nothing.")
        out = "\n".join(chronicler.second_ing(text))
        self.assertIn("**Second sentences opening on -ing:** 2 (consecutive: paragraphs 1 and 2)", out)
        self.assertNotIn("During", out)

    def test_archive_slot(self):
        ch = CHAPTER.replace("I cannot choose.", "The return is in this archive.")
        book = build(chapter=ch)
        out = "\n".join(chronicler.audit_scene(book, book.scene("note"), {}, slot="other"))
        self.assertIn("**The archive named:** 1 (the section's archive slot is `other`)", out)
        out = "\n".join(chronicler.audit_scene(book, book.scene("note"), {}, slot="note"))
        self.assertIn("**The archive named:** 1.", out)

    def test_budget_waiver_needs_a_note(self):
        cards = CARDS.replace('exemplars = ["crossing"]', 'exemplars = ["crossing"]\nwaive = ["budget"]')
        book = build(cards=cards)
        findings = []
        chronicler.check_cards(book, book.section("sec"), findings)
        msgs = " | ".join(m for _, _, m in findings)
        self.assertNotIn("papers in play", msgs)
        self.assertIn("a waiver says why", msgs)


class SheetAndThreadTest(unittest.TestCase):
    def test_sheet_lists_the_record_and_what_is_open(self):
        book = build()
        text = chronicler.sheet(book, book.section("sec"), "note")
        self.assertIn("## note (1836/1837, 220 words, drafted)", text)
        self.assertIn("| Reuben Thorne's note | in-world |", text)
        self.assertIn("**Open in the finding aid:** `reuben-note`: held, credibility", text)
        self.assertIn("- [ ] Would each paper exist", text)
        self.assertIn("**silence `fire`:**", text)

    def test_thread_by_section_and_by_movement(self):
        book = build()
        self.assertEqual([s.slug for s in chronicler.thread(book, "1.1.1")], ["sec"])
        self.assertEqual([s.slug for s in chronicler.thread(book, "1.1")], ["sec"])
        self.assertEqual(chronicler.thread(book, "9.9"), [])


PAIRS = "# Pairs\n\n## note\n\n- **Hangs on:** the note.\n\n### Before\n\nThe old dry note.\n"


class PairsAndBlindTest(unittest.TestCase):
    def book(self):
        b = build(cards=CARDS + 'pairs = ["note", "nope"]\n')
        (b.ms / "style" / "chronicler_pairs.md").write_text(PAIRS, encoding="utf-8")
        return b

    def test_packet_carries_the_pair(self):
        b = self.book()
        text = chronicler.build_packet(b, b.section("sec"), b.scene("note"))
        self.assertIn("The old dry note.", text)
        self.assertIn("- **Hangs on:** the note.", text)
        self.assertIn("pair 'nope' is not in", text)

    def test_blind_packet_never_shows_two_versions_or_names(self):
        b = self.book()
        old, chronicler.BLIND_ANCHORS = chronicler.BLIND_ANCHORS, ["note:before", "gone:now"]
        try:
            text, key = chronicler.build_blind(b, b.scene("note"))
        finally:
            chronicler.BLIND_ANCHORS = old
        self.assertEqual(key, ["1 = NEW (note)"])
        self.assertNotIn("The old dry note.", text)
        self.assertNotIn("sec/", text)


if __name__ == "__main__":
    unittest.main()
