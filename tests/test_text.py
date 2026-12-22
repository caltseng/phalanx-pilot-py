import unittest

from pilot import slugify, truncate, word_count


class SlugifyTests(unittest.TestCase):
    def test_lowercases_and_hyphenates(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_strips_edge_separators(self):
        self.assertEqual(slugify("  Phalanx! "), "phalanx")

    def test_collapses_consecutive_separators(self):
        self.assertEqual(slugify("Hello,  World"), "hello-world")
        self.assertEqual(slugify("a -- b__c"), "a-b-c")


class TruncateTests(unittest.TestCase):
    def test_leaves_fitting_text_unchanged(self):
        self.assertEqual(truncate("hello", 6), "hello")
        self.assertEqual(truncate("hello", 5), "hello")

    def test_includes_suffix_in_width(self):
        self.assertEqual(truncate("hello world", 8), "hello...")
        self.assertEqual(truncate("caf\u00e9 noir", 5, "!"), "caf\u00e9!")
        self.assertEqual(truncate("hello", 3), "...")
        self.assertEqual(truncate("hello", 0, ""), "")

    def test_rejects_width_shorter_than_suffix(self):
        with self.assertRaises(ValueError):
            truncate("a", 2)


class WordCountTests(unittest.TestCase):
    def test_counts_words(self):
        self.assertEqual(word_count("one two  three"), 3)

    def test_empty(self):
        self.assertEqual(word_count(""), 0)


if __name__ == "__main__":
    unittest.main()
