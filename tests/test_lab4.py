import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from lab4 import (
    analyze_text,
    count_sentences,
    count_words,
    extract_emails,
    extract_hashtags,
    extract_mentions,
    extract_variant_data,
    find_substring,
    format_analysis_results,
    format_string_f,
    format_string_method,
    parse_csv_data,
    replace_substring,
    split_text,
    validate_phone_number,
    word_frequency,
)


class TestTextAnalyzer(unittest.TestCase):

    def test_find_substring(self):
        self.assertEqual(find_substring("Hello, world!", "world"), 7)
        self.assertEqual(find_substring("Hello, world!", "Python"), -1)

    def test_replace_substring(self):
        self.assertEqual(replace_substring("Hello, world!", "world", "Python"), "Hello, Python!")
        self.assertEqual(replace_substring("foo bar foo", "foo", "baz"), "baz bar baz")

    def test_split_text(self):
        self.assertEqual(split_text("Hello, world!", ", "), ["Hello", "world!"])
        self.assertEqual(split_text("a b c"), ["a", "b", "c"])

    def test_format_string_f(self):
        self.assertEqual(format_string_f("Alice", 30), "Мене звати Alice і мені 30 років.")

    def test_format_string_method(self):
        self.assertEqual(format_string_method("Bob", 25), "Мене звати Bob і мені 25 років.")

    def test_extract_emails(self):
        text = "Contact us at info@example.com or support@test.com"
        expected = ["info@example.com", "support@test.com"]
        self.assertEqual(extract_emails(text), expected)
        self.assertEqual(extract_emails("No emails here"), [])

    def test_validate_phone_number(self):
        self.assertTrue(validate_phone_number("+380123456789"))
        self.assertTrue(validate_phone_number("+380671112233"))
        self.assertFalse(validate_phone_number("12345"))
        self.assertFalse(validate_phone_number("0671112233"))

    def test_extract_hashtags(self):
        text = "I love #Python and #Programming"
        expected = ["#Python", "#Programming"]
        self.assertEqual(extract_hashtags(text), expected)
        self.assertEqual(extract_hashtags("Plain text"), [])

    def test_extract_mentions(self):
        text = "Hello @user1 and @user2"
        expected = ["@user1", "@user2"]
        self.assertEqual(extract_mentions(text), expected)
        self.assertEqual(extract_mentions("No mentions"), [])

    def test_count_words(self):
        self.assertEqual(count_words("This is a test sentence."), 5)
        self.assertEqual(count_words(""), 0)

    def test_count_sentences(self):
        self.assertEqual(count_sentences("This is one. This is two! Is this three?"), 3)
        self.assertEqual(count_sentences(""), 0)

    def test_word_frequency(self):
        freq = word_frequency("Cat dog cat bird CAT")
        self.assertEqual(freq["cat"], 3)
        self.assertEqual(freq["dog"], 1)
        self.assertEqual(freq["bird"], 1)

    def test_analyze_and_format_results(self):
        sample = "Hello @dev #ai! Second sentence here"
        res = analyze_text(sample)
        self.assertEqual(res["sentence_count"], 2)
        self.assertEqual(res["emails"], [])
        self.assertEqual(res["hashtags"], ["#ai"])
        self.assertEqual(res["mentions"], ["@dev"])
        formatted = format_analysis_results(res)
        self.assertIn("Кількість речень: 2", formatted)

    def test_variant_3_neural_versions_and_csv(self):
        text = "Моделі NT-Net v5.3 та NeuroCore v2.10 працюють у системі."
        pattern = r'\b[A-Za-z][A-Za-z0-9-]*\s+v\d+(?:\.\d+)+\b'
        self.assertEqual(extract_variant_data(text, pattern), ["NT-Net v5.3", "NeuroCore v2.10"])

        csv_input = "model,version,score\nNT-Net,v5.3,95.5\n"
        self.assertEqual(parse_csv_data(csv_input), [{"model": "NT-Net", "version": "v5.3", "score": 95.5}])


if __name__ == '__main__':
    unittest.main(verbosity=2)
