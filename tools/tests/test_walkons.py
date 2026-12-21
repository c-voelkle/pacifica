"""Tests for the walk-on rule: tools/lint_walkons.py and the register in tools/outline.py."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import lint_walkons  # noqa: E402
import outline  # noqa: E402

CAPS, BUILD, PERSON = lint_walkons.load_config()


def kinds(sentence):
    return [k for k, _ in lint_walkons.hits_in(sentence, BUILD, PERSON)]


class LintHits(unittest.TestCase):
    def test_the_triad(self):
        h = kinds("He was a stout, square, clean-shaven man near forty who had been a jeweler.")
        self.assertEqual(h.count("build"), 2)
        self.assertIn("intro", h)
        self.assertIn("age", h)

    def test_attributive_build_and_predicative(self):
        self.assertEqual(kinds("A big Hawaiian off one of the river schooners was shouting."), ["build"])
        self.assertEqual(kinds("He was lean, and the first joint was gone from two fingers."), ["build"])

    def test_not_the_formula(self):
        self.assertEqual(kinds("There was a man in the plaza at Chihuahua buying hair."), [])
        self.assertEqual(kinds("He was a merchant who had come out with a wagon of goods."), [])
        self.assertEqual(kinds("It ran out into the square, two hundred men in it to their ankles."), [])
        self.assertEqual(kinds("Forty-odd Indians in the same coats were turning left together."), [])

    def test_rounded_age(self):
        self.assertEqual(kinds("A short man of forty or so came across the yard."), ["build", "age"])
        self.assertNotIn("age", kinds("He was a short, broad, bowlegged man twenty years older than Elias."))


class Register(unittest.TestCase):
    def test_split_entries_keeps_commas_inside_a_tag(self):
        self.assertEqual(outline.split_entries("CT-ELIAS, the paymaster (counts twice, with his lips), the queue"),
                         ["CT-ELIAS", "the paymaster (counts twice, with his lips)", "the queue"])

    def test_tag_keys_drop_common_words_and_plurals(self):
        _, ignore = outline.load_walkon_words()
        self.assertEqual(outline.tag_keys("two finger joints gone", ignore), ["finger", "joint", "gone"])


if __name__ == "__main__":
    unittest.main()
