import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from blind_packet import split_reader_edition  # noqa: E402

EDITION = """# Pacifica

# Book I

## Part 1

### Chapter 1

*Here · 1840*

First chapter's prose.

### Chapter 2

*There · 1841*

### Chapter 3

*Elsewhere · 1842*

Third chapter's prose.

## Part 2

### Chapter 4

*Later · 1850*

Fourth.
"""


class SplitTest(unittest.TestCase):
    def test_text_so_far_keeps_written_chapters_and_drops_planned_ones(self):
        so_far, chapter = split_reader_edition(EDITION, 3)
        self.assertIn("First chapter's prose.", so_far)
        self.assertNotIn("### Chapter 2", so_far)
        self.assertTrue(chapter.startswith("### Chapter 3"))
        self.assertIn("Third chapter's prose.", chapter)

    def test_a_new_part_ends_the_chapter(self):
        _, chapter = split_reader_edition(EDITION, 3)
        self.assertNotIn("Part 2", chapter)
        self.assertNotIn("Fourth.", chapter)

    def test_unknown_chapter(self):
        with self.assertRaises(ValueError):
            split_reader_edition(EDITION, 9)


if __name__ == "__main__":
    unittest.main()
