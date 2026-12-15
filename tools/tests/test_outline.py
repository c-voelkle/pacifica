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
REGISTRY = {"CT-ELIAS", "CT-THORNE-FATHER", "CT-KIT-CARSON"}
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


def build(body, front=FRONT, pins=""):
    d = Path(tempfile.mkdtemp())
    if pins:
        (d / "whereabouts.toml").write_text(pins, encoding="utf-8")
    (d / "structure.toml").write_text(STRUCTURE, encoding="utf-8")
    sec = d / "sections" / "sec"
    sec.mkdir(parents=True)
    (sec / "section.toml").write_text(SECTION, encoding="utf-8")
    (sec / "one.md").write_text(front + textwrap.dedent(body), encoding="utf-8")
    return d


def run_check(body, front=FRONT, pins="", cr_ids=frozenset(), level="error", cast=None):
    cast = {} if cast is None else cast
    d = build(body, front, pins)
    structure, sections, findings = outline.load_book(d)
    pin_list = outline.load_pins(d, findings)
    out = outline.check(structure, sections, findings, REGISTRY, FACTS, VOICES, pin_list, set(cr_ids), cast)
    return [m for lvl, w, m in out if lvl == level], sections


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
        return outline.check(structure, sections, findings, REGISTRY, FACTS, VOICES, [], set(), {})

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


class PinTest(unittest.TestCase):
    """manuscript/whereabouts.toml: where a person has to be, or cannot be."""
    CARSON = """[[pin]]
person = "CT-KIT-CARSON"
when = "1834-11/1835-03"
not_at = ["Taos"]
source = "CR-108-R2 A3"
"""
    SCENE = """§ fire · elias · {when}
<!--
where: {where}
present: CT-ELIAS, CT-KIT-CARSON
turn: t
synopsis: s
reveals: culture: c
status: drafted
-->

Carson by the fire.
"""

    def test_carson_at_taos_in_the_first_winter_is_an_error(self):
        errs, _ = run_check(self.SCENE.format(when="1835-01", where="Taos, Reuben's house"), pins=self.CARSON)
        self.assertTrue(any("pinned not at Taos" in e for e in errs), errs)

    def test_second_winter_is_clean_and_overlap_only_warns(self):
        errs, _ = run_check(self.SCENE.format(when="1836-01", where="Taos"), pins=self.CARSON)
        self.assertEqual(errs, [])
        warns, _ = run_check(self.SCENE.format(when="1835", where="Taos"), pins=self.CARSON, level="warning")
        self.assertTrue(any("check the day" in w for w in warns), warns)

    def test_at_pin_and_bad_pin(self):
        pin = 'person = "CT-KIT-CARSON"\nwhen = "1835-01"\nat = ["Snake"]\nsource = "x"\n'
        errs, _ = run_check(self.SCENE.format(when="1835-01", where="Taos"), pins="[[pin]]\n" + pin)
        self.assertTrue(any("pinned at Snake" in e for e in errs), errs)
        errs, _ = run_check(GOOD, pins='[[pin]]\nperson = "CT-NOBODY"\nwhen = "1835"\n')
        self.assertTrue(any("no 'source'" in e for e in errs))
        self.assertTrue(any("either 'at' or 'not_at'" in e for e in errs))
        self.assertTrue(any("CT-NOBODY" in e for e in errs))


class CanonTest(unittest.TestCase):
    def test_unknown_cr_and_affected(self):
        front = FRONT.replace('turn = "t"', 'turn = "t"\ncanon = ["CR-108-R2", "CR-999"]')
        errs, secs = run_check(GOOD, front=front, cr_ids={"CR-108", "CR-108-R2"})
        self.assertTrue(any("CR-999" in e for e in errs), errs)
        for crs, hit in ((["CR-108"], True), (["CR-108-R2"], True), (["CR-108-R1"], False), (["CR-10"], False)):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                outline.cmd_affected(secs, crs)
            self.assertEqual("`sec/one`" in buf.getvalue(), hit, crs)


class CastTest(unittest.TestCase):
    """CR-107: twelve Core POVs, none of the Five (young Logan 1862–1865 excepted), interchapters, caps."""
    CAST = {
        "core": [{"voice": "elias", "person": "CT-ELIAS"},
                 {"voice": "sibert", "person": "CT-SIBERT", "until": "1927-10", "_until": (1927, 10, None)}],
        "five": {"members": ["CT-LOGAN-TURNER", "CT-SOBERANES"],
                 "exception": [{"person": "CT-LOGAN-TURNER", "when": "1862/1865", "_span": ((1862, None, None), (1865, None, None))}]},
        "interchapter_caps": {"CT-LOGAN-TURNER": 3},
    }
    REG = {"CT-ELIAS", "CT-SIBERT", "CT-LOGAN-TURNER", "CT-SOBERANES", "CT-HISA"}
    FACTS_ = {"CT-ELIAS": {"born": 1824, "died": 1887}}

    def units(self, *metas):
        d = Path(tempfile.mkdtemp())
        slugs = [f"u{i}" for i in range(len(metas))]
        (d / "structure.toml").write_text(STRUCTURE.replace('sections = ["sec"]', "sections = " + str(slugs).replace("'", '"')), encoding="utf-8")
        for slug, meta in zip(slugs, metas):
            (d / "sections" / slug).mkdir(parents=True)
            (d / "sections" / slug / "section.toml").write_text(meta, encoding="utf-8")
        structure, sections, findings = outline.load_book(d)
        out = outline.check(structure, sections, findings, self.REG, self.FACTS_, VOICES, [], set(), self.CAST)
        return [m for lvl, w, m in out if lvl == "error"], sections

    def plan(self, voices, when):
        return f'title = "t"\nwhen = "{when}"\nvoices = {voices}\nchapters = []\n'

    def inter(self, person, when, voice="x"):
        return (f'kind = "interchapter"\ntitle = "t"\nheading = "h"\nperson = "{person}"\n'
                f'when = "{when}"\nvoices = ["{voice}"]\nchapters = []\n')

    def test_planned_core_section_is_clean_and_numbering_skips_interchapters(self):
        errs, secs = self.units(self.plan('["elias"]', "1850"), self.inter("CT-HISA", "1858", "hisa"),
                                self.plan('["elias"]', "1860"))
        self.assertEqual(errs, [])
        self.assertEqual([s.number for s in secs], ["1.1.1", "I-1", "1.1.2"])

    def test_the_coda(self):
        coda = 'kind = "coda"\ntitle = "The Reading Room"\nwhen = "2026"\nvoices = ["chronicler"]\nchapters = []\n'
        errs, secs = self.units(self.plan('["elias"]', "1850"), self.inter("CT-HISA", "1858", "hisa"), coda)
        self.assertEqual(errs, [])
        self.assertEqual([s.number for s in secs], ["1.1.1", "I-1", "Coda"])
        errs, _ = self.units(coda.replace('["chronicler"]', '["elias"]'))
        self.assertTrue(any("the Chronicler's alone" in e for e in errs), errs)

    def test_non_core_voice_death_and_until(self):
        errs, _ = self.units(self.plan('["soberanes"]', "1890"))
        self.assertTrue(any("not one of the twelve Core POVs" in e for e in errs), errs)
        errs, _ = self.units(self.plan('["elias"]', "1890"))
        self.assertTrue(any("died in 1887" in e for e in errs), errs)
        errs, _ = self.units(self.plan('["sibert"]', "1928"))
        self.assertTrue(any("only until 1927-10" in e for e in errs), errs)

    def test_the_five_and_logans_window(self):
        errs, _ = self.units(self.inter("CT-LOGAN-TURNER", "1863", "logan"))
        self.assertEqual(errs, [])
        errs, _ = self.units(self.inter("CT-LOGAN-TURNER", "1870", "logan"))
        self.assertTrue(any("sits among the Five" in e for e in errs), errs)
        errs, _ = self.units(self.inter("CT-SOBERANES", "1863", "soberanes"))
        self.assertTrue(any("sits among the Five" in e for e in errs), errs)

    def test_interchapter_core_voice_and_cap(self):
        errs, _ = self.units(self.inter("CT-ELIAS", "1850", "elias"))
        self.assertTrue(any("is a Core POV" in e for e in errs), errs)
        errs, _ = self.units(self.inter("CT-HISA", "1858", "hisa"), self.inter("CT-HISA", "1877", "hisa"))
        self.assertTrue(any("the cap is 1" in e for e in errs), errs)
        errs, _ = self.units(*[self.inter("CT-LOGAN-TURNER", y, "logan") for y in ("1862", "1863", "1865")])
        self.assertEqual(errs, [])

    def test_scene_voice_outside_the_core(self):
        errs, _ = run_check(GOOD, cast={"core": [{"voice": "elias", "person": "CT-ELIAS"}]})
        self.assertEqual(errs, [])
        errs, _ = run_check(GOOD, cast={"core": [{"voice": "julian", "person": "CT-ELIAS"}]})
        self.assertTrue(any("not a Core POV" in e for e in errs), errs)


class ProcedureFieldTest(unittest.TestCase):
    """PROCEDURE.md Stage 2: stubs carry build, unsaid and weight; chapters in stubs carry mode."""
    STUB = """§ plan · elias · 1844-11
<!--
where: La Brea
present: CT-ELIAS
turn: t
synopsis: s
reveals: culture: c
status: stub
{extra}-->
"""

    def test_working_files_are_not_chapters(self):
        d = build(self.STUB.format(extra="build: b\nunsaid: u\nweight: scene\n"))
        for name in ("brief.md", "research.md", "notes.md"):
            (d / "sections" / "sec" / name).write_text("# working file\n", encoding="utf-8")
        (d / "sections" / "sec" / "stray.md").write_text("# not listed\n", encoding="utf-8")
        _, _, findings = outline.load_book(d)
        errs = [m for lvl, w, m in findings if lvl == "error"]
        self.assertEqual(errs, ["chapter file not listed in section.toml"], errs)

    def test_stub_without_fields_warns_and_bad_values_fail(self):
        warns, _ = run_check(self.STUB.format(extra=""), level="warning")
        self.assertTrue(any("needs build, unsaid, weight" in w for w in warns), warns)
        self.assertTrue(any("needs its mode" in w for w in warns), warns)
        errs, _ = run_check(self.STUB.format(extra="build: b\nunsaid: u\nweight: huge\n"))
        self.assertTrue(any("weight 'huge'" in e for e in errs), errs)
        front = FRONT.replace('turn = "t"', 'turn = "t"\nmode = "epic"')
        errs, _ = run_check(self.STUB.format(extra="build: b\nunsaid: u\nweight: scene\n"), front=front)
        self.assertTrue(any("mode 'epic'" in e for e in errs), errs)

    def test_complete_stub_is_clean(self):
        front = FRONT.replace('turn = "t"', 'turn = "t"\nmode = "pov"\nmode_note = "Elias alone."')
        body = self.STUB.format(extra="build: b\nunsaid: u\nweight: set-piece\n")
        errs, _ = run_check(body, front=front)
        self.assertEqual(errs, [])
        warns, _ = run_check(body, front=front, level="warning")
        self.assertFalse([w for w in warns if "PROCEDURE" in w or "mode" in w], warns)


class ProseAuditTest(unittest.TestCase):
    def test_openers_and_tics_on_a_small_section(self):
        import prose_audit
        body = GOOD.replace("His", "His father counted the days. The note was due.\n\nAnd the river rose. He counted again.")
        structure, sections, findings = outline.load_book(build(body))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            prose_audit.cmd_openers(sections, "sec", None)
            prose_audit.cmd_tics(sections, [])
        out = buf.getvalue()
        self.assertIn("↳ And the river rose.", out)
        self.assertIn("Cross-section tics", out)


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


class LayoutTest(unittest.TestCase):
    """Folders in reading order (author, 15 December 2026): plan, apply, load from the new layout."""
    STRUCT = """title = "Test"
[[book]]
id = "b"
title = "B"
synopsis = "A book."
  [[book.movement]]
  id = "m"
  folder = "road"
  synopsis = "A movement."
  sections = ["first", "inter", "second", "inter-two", "inter-three"]
"""

    def make(self):
        d = Path(tempfile.mkdtemp())
        (d / "structure.toml").write_text(self.STRUCT, encoding="utf-8")
        metas = {"first": SECTION, "second": SECTION.replace('"one"', '"two"'),
                 "inter": 'kind = "interchapter"\ntitle = "I"\n', "inter-two": 'kind = "interchapter"\ntitle = "J"\n',
                 "inter-three": 'kind = "interchapter"\ntitle = "K"\n'}
        for slug, meta in metas.items():
            (d / "sections" / slug).mkdir(parents=True)
            (d / "sections" / slug / "section.toml").write_text(meta, encoding="utf-8")
        (d / "sections" / "first" / "one.md").write_text(FRONT + GOOD, encoding="utf-8")
        (d / "sections" / "second" / "two.md").write_text(FRONT + GOOD, encoding="utf-8")
        return d

    def test_plan(self):
        d = self.make()
        structure, sections, findings = outline.load_book(d)
        plan = {sec.slug: (folder, files) for sec, folder, files in outline.layout_plan(structure, sections)}
        self.assertEqual(plan["first"], ("1-b/1.1-road/1.1.1-first", {"one": "01-one.md"}))
        self.assertEqual(plan["inter"][0], "1-b/1.1-road/1.1.1a-I1-inter")
        self.assertEqual(plan["second"], ("1-b/1.1-road/1.1.2-second", {"two": "02-two.md"}))
        self.assertEqual(plan["inter-two"][0], "1-b/1.1-road/1.1.2a-I2-inter-two")
        self.assertEqual(plan["inter-three"][0], "1-b/1.1-road/1.1.2b-I3-inter-three")
        self.assertTrue(any("folder out of order" in m for _, _, m in findings))

    def test_apply_and_reload(self):
        d = self.make()
        structure, sections, findings = outline.load_book(d)
        with contextlib.redirect_stdout(io.StringIO()):
            outline.cmd_layout(structure, sections, True, d)
        self.assertTrue((d / "1-b/1.1-road/1.1.2-second/02-two.md").exists())
        self.assertFalse((d / "sections").exists())
        structure, sections, findings = outline.load_book(d)
        self.assertEqual([f for f in findings if f[0] != "info"], [])
        self.assertEqual([c.slug for s in sections for c in s.chapters], ["one", "two"])
        self.assertEqual(sections[2].toml_path.endswith("1.1.2-second/section.toml"), True)
