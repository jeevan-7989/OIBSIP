import string
import unittest

from password_generator import (
    DIGITS,
    LOWERCASE,
    SYMBOLS,
    UPPERCASE,
    generate_password,
    password_strength,
)


class PasswordGeneratorTests(unittest.TestCase):
    def test_default_password_length_and_character_types(self) -> None:
        password = generate_password(16)
        self.assertEqual(len(password), 16)
        self.assertTrue(any(character in UPPERCASE for character in password))
        self.assertTrue(any(character in LOWERCASE for character in password))
        self.assertTrue(any(character in DIGITS for character in password))
        self.assertTrue(any(character in SYMBOLS for character in password))

    def test_password_uses_only_selected_character_types(self) -> None:
        password = generate_password(
            12,
            include_uppercase=False,
            include_lowercase=False,
            include_digits=True,
            include_symbols=False,
        )
        self.assertTrue(all(character in string.digits for character in password))

    def test_password_length_validation(self) -> None:
        with self.assertRaises(ValueError):
            generate_password(7)

    def test_character_type_validation(self) -> None:
        with self.assertRaises(ValueError):
            generate_password(
                12,
                include_uppercase=False,
                include_lowercase=False,
                include_digits=False,
                include_symbols=False,
            )

    def test_password_strength(self) -> None:
        self.assertEqual(password_strength("123"), "Weak")
        self.assertIn(password_strength("Ab3x"), ("Weak", "Medium"))
        self.assertEqual(
            password_strength("Aa1!abcdefghijkl"),
            "Strong",
        )


if __name__ == "__main__":
    unittest.main()
