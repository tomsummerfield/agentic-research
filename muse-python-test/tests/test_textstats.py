import os
import sys
import unittest

sys.path.insert(
    0, os.path.join(os.path.dirname(__file__), "..", "src")
)

from textstats import most_common_word, reading_time_minutes, word_count


class TestWordCount(unittest.TestCase):
    def test_counts_words(self):
        self.assertEqual(word_count("Hello brave new world"), 4)

    def test_empty_string(self):
        self.assertEqual(word_count(""), 0)

    def test_punctuation_is_ignored(self):
        self.assertEqual(word_count("Hello, world! Hello..."), 3)


class TestMostCommonWord(unittest.TestCase):
    def test_finds_most_common(self):
        self.assertEqual(most_common_word("the cat sat on the mat"), "the")

    def test_case_insensitive(self):
        self.assertEqual(most_common_word("Cat cat CAT dog"), "cat")

    def test_no_words_returns_none(self):
        self.assertIsNone(most_common_word("... !!!"))

    def test_tie_breaks_by_first_seen(self):
        self.assertEqual(most_common_word("beta alpha alpha beta"), "beta")


class TestReadingTime(unittest.TestCase):
    def test_estimates_minutes(self):
        text = " ".join(["word"] * 400)
        self.assertEqual(reading_time_minutes(text), 2.0)

    def test_custom_speed(self):
        text = " ".join(["word"] * 100)
        self.assertEqual(reading_time_minutes(text, words_per_minute=50), 2.0)

    def test_rejects_non_positive_speed(self):
        with self.assertRaises(ValueError):
            reading_time_minutes("hello", words_per_minute=0)


if __name__ == "__main__":
    unittest.main()
