"""Tests for tools/outline.py: the scene-line format, the record and the checks."""
import contextlib
import io
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import outline  # noqa: E402

VOICES = {"elias": {"name": "Elias Thorne", "layer": "pov"},
          "chronicler": {"name": "The Chronicler", "layer": "chronicler"}}
REGISTRY = {"CT-ELIAS", "CT-THORNE-FATHER"}
FACTS = {"CT-ELIAS": {"born": 1824, "born_approx": True}, "CT-THORNE-FATHER": {"born": 1798, "died": 1837}}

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
FRONT = """+++
dateline = "Somewhere · 1837"
synopsis = "s"
turn = "t"
+++

"""
GOOD = """§ crossing · elias · 1837-06
<!--
where: the Arkansas
present: CT-ELIAS, CT-THORNE-FATHER
turn: he drowns
synopsis: the crossing
reveals: economy: one note, one day
status: drafted
-->

His father had been counting days.

§ note · chronicler · 1836/1837
<!--
where: the archive
present: CT-THORNE-FATHER
turn: the sources part
synopsis: the note
reveals: economy: the Panic
cites: the outfitter's papers
status: drafted
-->

Reuben's note survives.
"""


def build(body, front=FRONT):
    d = Path(tempfile.mkdtemp())
    (d / "structure.toml").write_text(STRUCTURE, encoding="utf-8")
    sec = d / "sections" / "sec"
    sec.mkdir(parents=True)
    (sec / "section.toml").write_text(SECTION, encoding="utf-8")
    (sec / "one.md").write_text(front + textwrap.dedent(body), encoding="utf-8")
    return d


def run_check(body, front=FRONT):
    structure, sections, findings = outline.load_book(build(body, front))
    out = outline.check(structure, sections, findings, REGISTRY, FACTS, VOICES)
    return [m for lvl, w, m in out if lvl == "error"], sections


class WhenTest(unittest.TestCase):
    def test_forms(self):
        self.assertEqual(outline.parse_when("1846-06-24"), ((1846, 6, 24), (1846, 6, 24)))
        self.assertEqual(outline.parse_when("1841-06/1841-08"), ((1841, 6, None), (1841, 8, None)))
        self.assertEqual(outline.parse_when("1837/?"), ((1837, None, None), None))
        self.assertEqual(outline.fmt_when(*outline.parse_when("1841-06/1841-08")), "June–August 1841")

    def test_bad(self):
        for s in ("June 1846", "1846-13", "1840/1839", "?"):
            with self.assertRaises(ValueError):
                outline.parse_when(s)


class CheckTest(unittest.TestCase):
    def test_good_chapter_passes(self):
        errors, sections = run_check(GOOD)
        self.assertEqual(errors, [])
        self.assertEqual([s.id for s in sections[0].chapters[0].scenes], ["crossing", "note"])

    def test_bad_scene_line(self):
        errors, _ = run_check(GOOD.replace("§ crossing · elias · 1837-06", "§ Crossing, elias, 1837"))
        self.assertTrue(any("bad § line" in e for e in errors))

    def test_missing_field_and_unknown_voice(self):
        errors, _ = run_check(GOOD.replace("turn: he drowns\n", "").replace("· elias ·", "· hannah ·"))
        self.assertTrue(any("no 'turn'" in e for e in errors))
        self.assertTrue(any("voice 'hannah'" in e for e in errors))

    def test_literal_break_and_old_marker(self):
        errors, _ = run_check(GOOD.replace("His father", "* * *\n\n<!-- pov: elias -->\n\nHis father"))
        self.assertTrue(any("* * *" in e for e in errors))
        self.assertTrue(any("old layer/pov/year marker" in e for e in errors))

    def test_dead_man_present(self):
        errors, _ = run_check(GOOD.replace("1837-06", "1838-06"))
        self.assertTrue(any("died in 1837" in e for e in errors))

    def test_chronicler_may_write_about_the_dead(self):
        errors, _ = run_check(GOOD.replace("1836/1837", "1836/1931"))
        self.assertEqual(errors, [])

    def test_pov_time_runs_back(self):
        body = GOOD + GOOD.split("\n\n§ note")[0].replace("crossing ·", "earlier ·").replace("1837-06", "1836-01")
        errors, _ = run_check(body)
        self.assertTrue(any("runs back" in e for e in errors))

    def test_flashback_allows_it(self):
        back = GOOD.split("\n\n§ note")[0].replace("crossing ·", "earlier ·").replace("1837-06", "1836-01").replace("status: drafted", "flashback: yes\nstatus: drafted")
        errors, _ = run_check(GOOD + "\n" + back)
        self.assertEqual(errors, [])

    def test_stub_rules(self):
        stub = GOOD.replace("status: drafted\n-->\n\nHis father had been counting days.", "status: stub\n-->")
        errors, _ = run_check(stub)
        self.assertEqual(errors, [])
        errors, _ = run_check(GOOD.replace("status: drafted\n-->\n\nHis father", "status: stub\n-->\n\nHis father"))
        self.assertTrue(any("a stub has no prose" in e for e in errors))

    def test_reveals_and_cites(self):
        errors, _ = run_check(GOOD.replace("reveals: economy: one note", "reveals: gossip: one note")
                              .replace("cites: the outfitter's papers\n", ""))
        self.assertTrue(any("reveals category 'gossip'" in e for e in errors))
        self.assertTrue(any("cites its sources" in e for e in errors))

    def test_unknown_person_and_locked_chapter(self):
        front = FRONT.replace('turn = "t"', 'turn = "t"\nlocked = 2026-12-13')
        errors, _ = run_check(GOOD.replace("CT-ELIAS, CT-THORNE", "CT-NOBODY, CT-THORNE"), front)
        self.assertTrue(any("CT-NOBODY" in e for e in errors))
        self.assertTrue(any("chapter is locked" in e for e in errors))


class StyleTest(unittest.TestCase):
    def findings(self, body):
        structure, sections, findings = outline.load_book(build(body))
        return outline.check(structure, sections, findings, REGISTRY, FACTS, VOICES)

    def test_mentioned_dead_man_is_fine_and_unknown_id_is_not(self):
        body = GOOD.replace("1837-06", "1838-06").replace("present: CT-ELIAS, CT-THORNE-FATHER", "present: CT-ELIAS\nmentioned: CT-THORNE-FATHER")
        self.assertEqual([m for l, w, m in self.findings(body) if l == "error"], [])
        body = body.replace("mentioned: CT-THORNE-FATHER", "mentioned: CT-NOBODY")
        self.assertTrue(any("CT-NOBODY" in m for l, w, m in self.findings(body) if l == "error"))

    def test_bridge_and_none(self):
        body = GOOD.replace("reveals: economy: one note, one day", "reveals: none: a bridge")
        warns = [m for l, w, m in self.findings(body) if l == "warning"]
        self.assertTrue(any("reveals nothing" in m for m in warns))
        warns = [m for l, w, m in self.findings(body.replace("status: drafted", "kind: bridge\nstatus: drafted", 1)) if l == "warning"]
        self.assertFalse(any("reveals nothing" in m for m in warns))
        errors = [m for l, w, m in self.findings(GOOD.replace("status: drafted", "kind: interlude\nstatus: drafted", 1)) if l == "error"]
        self.assertTrue(any("kind 'interlude'" in m for m in errors))

    def test_long_turn_and_two_clause_reveal_warn(self):
        body = GOOD.replace("turn: he drowns", "turn: " + "word " * 30).replace("one note, one day", "one note. A second thought")
        warns = [m for l, w, m in self.findings(body) if l == "warning"]
        self.assertTrue(any("turn is over" in m for m in warns))
        self.assertTrue(any("more than one clause" in m for m in warns))


class ThreadTest(unittest.TestCase):
    """plants / pays-off: one plant per thread, paid off later in reading order."""

    def threads(self, first, second):
        body = GOOD.replace("status: drafted\n-->\n\nHis", first + "status: drafted\n-->\n\nHis")
        body = body.replace("status: drafted\n-->\n\nReuben", second + "status: drafted\n-->\n\nReuben")
        return run_check(body)

    def test_plant_then_payoff_is_clean_and_listed(self):
        errs, secs = self.threads("plants: the-note, open-end\n", "pays-off: the-note\n")
        self.assertEqual(errs, [])
        idx = outline.threads_index(secs)
        self.assertEqual([s.id for s in idx["the-note"][1]], ["note"])
        self.assertEqual(idx["open-end"][1], [])
        self.assertIn("1.1.1/one/note", outline.thread_cell(secs[0].chapters[0].scenes[0], idx))

    def test_orphan_and_reverse_order(self):
        errs, _ = self.threads("pays-off: the-note\n", "")
        self.assertTrue(any("planted nowhere" in e for e in errs))
        errs, _ = self.threads("pays-off: the-note\n", "plants: the-note\n")
        self.assertTrue(any("planted later in reading order" in e for e in errs))

    def test_twice_planted_same_scene_and_bad_slug(self):
        errs, _ = self.threads("plants: the-note\n", "plants: the-note\n")
        self.assertTrue(any("already planted" in e for e in errs))
        errs, _ = self.threads("plants: x\npays-off: x\n", "")
        self.assertTrue(any("same scene" in e for e in errs))
        errs, _ = self.threads("plants: Flag_Rule\n", "")
        self.assertTrue(any("not a slug" in e for e in errs))


class RenderTest(unittest.TestCase):
    def test_reader_edition_draws_breaks_and_hides_records(self):
        d = build(GOOD)
        old = outline.MS
        try:
            structure, sections, _ = outline.load_book(d)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                outline.cmd_render(structure, sections, "reader", VOICES)
            text = buf.getvalue()
        finally:
            outline.MS = old
        self.assertIn("His father had been counting days.\n\n* * *\n\nReuben's note survives.", text)
        self.assertNotIn("§", text)
        self.assertNotIn("<!--", text)


class ManuscriptTest(unittest.TestCase):
    def test_repository_manuscript_checks_clean(self):
        structure, sections, findings = outline.load_book()
        out = outline.check(structure, sections, findings)
        self.assertEqual([f for f in out if f[0] == "error"], [])


if __name__ == "__main__":
    unittest.main()
