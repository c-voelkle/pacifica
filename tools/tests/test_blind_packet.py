"""Tests for tools/blind_packet.py, run on the manuscript as it stands.

They check the packet's rules, not its contents: no record, comment or registry ID
reaches a reviewer; B1's recent text starts at the previous section; recalled scenes
come from before it; B2's window holds WINDOW chapters; a missing summary stops the
script.
"""
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import blind_packet as bp  # noqa: E402
import outline  # noqa: E402

_, SECTIONS, _ = outline.load_book()
UNITS = bp.units(SECTIONS)


def written(n=2):
    """The index of a numbered chapter with at least n written sections before its section."""
    seen = []
    for i, u in enumerate(UNITS):
        if not u.sec.is_unnumbered and u.has_prose:
            if u.sec not in seen:
                seen.append(u.sec)
            if len(seen) > n:
                return i
    raise unittest.SkipTest("not enough written sections")


class PacketTest(unittest.TestCase):
    def test_nothing_but_prose_reaches_the_reviewer(self):
        i = written()
        files, _, _ = bp.continuity(SECTIONS, UNITS, i)
        files.update(bp.reader(SECTIONS, UNITS, i))
        for name, text in files.items():
            self.assertNotIn("<!--", text, name)
            self.assertNotIn("CT-", text, name)
            self.assertNotIn("status:", text, name)

    def test_continuity_recent_text_starts_at_the_previous_section(self):
        i = written()
        target = UNITS[i]
        files, rec, _ = bp.continuity(SECTIONS, UNITS, i)
        before = [u for u in UNITS[:i] if u.has_prose]
        numbered = [s for s in bp.sections_of(before) if not s.is_unnumbered and s is not target.sec]
        first = next(u for u in before if u.sec is numbered[-1])
        self.assertIn(first.render().split("\n")[0], files["recent.md"])
        recent_ids = {id(s) for u in before[before.index(first):] for s in u.ch.scenes}
        for s in rec:
            self.assertNotIn(id(s), recent_ids)
        self.assertLessEqual(len(rec), bp.RECALL_MAX)

    def test_reader_window_holds_the_last_chapters(self):
        i = written()
        files = bp.reader(SECTIONS, UNITS, i, window=3)
        heads = [l for l in files["recent.md"].splitlines() if l.startswith("### Chapter")]
        self.assertEqual(len(heads), 3)
        self.assertNotIn("ledger", files["memory.md"].lower().split("\n")[0])

    def test_a_missing_summary_stops_the_script(self):
        i = written()
        older = [u.sec for u in UNITS[:2]]
        real = bp.DIGESTS
        with tempfile.TemporaryDirectory() as d:
            bp.DIGESTS = pathlib.Path(d)
            try:
                with self.assertRaises(SystemExit):
                    bp.memory_text(older, with_ledger=False)
            finally:
                bp.DIGESTS = real

    def test_unknown_unit(self):
        with self.assertRaises(SystemExit):
            bp.find_unit(UNITS, "999")


if __name__ == "__main__":
    unittest.main()
