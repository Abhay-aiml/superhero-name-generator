import unittest

from project1 import ELEMENTS, generate_name, suggest_element


class GenerateNameTests(unittest.TestCase):
    def test_combines_inputs(self):
        self.assertEqual(generate_name("Fire", "Woman"), "Fire Woman")

    def test_trims_whitespace(self):
        self.assertEqual(generate_name("  Ice ", " Hero  "), "Ice Hero")

    def test_rejects_blank_element(self):
        with self.assertRaises(ValueError):
            generate_name("  ", "Hero")

    def test_rejects_blank_gender(self):
        with self.assertRaises(ValueError):
            generate_name("Earth", "")


class SuggestElementTests(unittest.TestCase):
    def test_suggestion_is_a_supported_element(self):
        self.assertIn(suggest_element(), ELEMENTS)


if __name__ == "__main__":
    unittest.main()
