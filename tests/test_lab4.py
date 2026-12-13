import os
import sys
import unittest

# Додаємо шлях до папки src, щоб можна було імпортувати lab4
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from lab4 import (
    find_substring,
    replace_substring,
    split_text,
    format_string_f,
    format_string_method,
    extract_emails,
    validate_phone_number,
    extract_hashtags,
    extract_mentions,
    count_words,
    count_sentences,
    word_frequency,
    extract_variant_data,
    parse_csv_data,
)


class TestTextAnalyzer(unittest.TestCase):

    def test_find_substring(self):
        """Тест для функції find_substring."""
        self.assertEqual(find_substring("Hello, world!", "world"), 7)
        self.assertEqual(find_substring("Hello, world!", "Python"), -1)

    def test_replace_substring(self):
        """Тест для функції replace_substring."""
        self.assertEqual(replace_substring("Hello, world!", "world", "Python"), "Hello, Python!")
        self.assertEqual(replace_substring("foo bar foo", "foo", "baz"), "baz bar baz")

    def test_split_text(self):
        """Тест для функції split_text."""
        self.assertEqual(split_text("Hello, world!", ", "), ["Hello", "world!"])
        self.assertEqual(split_text("one two three"), ["one", "two", "three"])

    def test_format_string_f(self):
        """Тест для функції format_string_f."""
        self.assertEqual(format_string_f("Alice", 30), "Мене звати Alice і мені 30 років.")

    def test_format_string_method(self):
        """Тест для функції format_string_method."""
        self.assertEqual(format_string_method("Bob", 25), "Мене звати Bob і мені 25 років.")

    def test_extract_emails(self):
        """Тест для функції extract_emails."""
        text = "Contact us at info@example.com or support@test.com"
        expected = ["info@example.com", "support@test.com"]
        self.assertEqual(extract_emails(text), expected)
        self.assertEqual(extract_emails("No emails here"), [])

    def test_validate_phone_number(self):
        """Тест для функції validate_phone_number."""
        self.assertTrue(validate_phone_number("+380123456789"))
        self.assertTrue(validate_phone_number("+380501112233"))
        self.assertFalse(validate_phone_number("12345"))
        self.assertFalse(validate_phone_number("0501112233"))

    def test_extract_hashtags(self):
        """Тест для функції extract_hashtags."""
        text = "I love #Python and #Programming"
        expected = ["#Python", "#Programming"]
        self.assertEqual(extract_hashtags(text), expected)
        self.assertEqual(extract_hashtags("Plain text without tags"), [])

    def test_extract_mentions(self):
        """Тест для функції extract_mentions."""
        text = "Hello @user1 and @user2"
        expected = ["@user1", "@user2"]
        self.assertEqual(extract_mentions(text), expected)
        self.assertEqual(extract_mentions("No mentions here"), [])

    def test_count_words(self):
        """Тест для функції count_words."""
        self.assertEqual(count_words("This is a test sentence."), 5)
        self.assertEqual(count_words(""), 0)

    def test_count_sentences(self):
        """Тест для функції count_sentences."""
        self.assertEqual(count_sentences("This is one. This is two! Is this three?"), 3)
        self.assertEqual(count_sentences(""), 0)

    def test_word_frequency(self):
        """Тест для функції word_frequency."""
        freq = word_frequency("Cat dog cat bird CAT")
        self.assertEqual(freq["cat"], 3)
        self.assertEqual(freq["dog"], 1)
        self.assertEqual(freq["bird"], 1)

    # === Власні тести для Варіанту 3 ===

    def test_extract_variant_3_neural_versions(self):
        """Тест вилучення версій нейромережі для Варіанту 3."""
        text = "Використовується NT-Net v5.3 та резервна модель NeuroCore v2.10."
        pattern = r'\b[A-Za-z][A-Za-z0-9-]*\s+v\d+(?:\.\d+)+\b'
        self.assertEqual(extract_variant_data(text, pattern), ["NT-Net v5.3", "NeuroCore v2.10"])

    def test_parse_csv_data_variant_3(self):
        """Тест парсингу CSV-даних для Варіанту 3."""
        csv_text = "model,version,accuracy\nNT-Net,v5.3,96.5\n"
        parsed = parse_csv_data(csv_text)
        self.assertEqual(parsed, [{"model": "NT-Net", "version": "v5.3", "accuracy": 96.5}])


if __name__ == '__main__':
    # Запуск тестів
    unittest.main(verbosity=2)
