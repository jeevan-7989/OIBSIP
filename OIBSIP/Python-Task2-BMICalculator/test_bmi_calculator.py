import unittest

from bmi_calculator import calculate_bmi, classify_bmi


class BMICalculatorTests(unittest.TestCase):
    def test_calculate_bmi(self) -> None:
        self.assertAlmostEqual(calculate_bmi(70, 1.75), 22.8571428571)

    def test_underweight(self) -> None:
        self.assertEqual(classify_bmi(18.49), "Underweight")

    def test_normal_weight(self) -> None:
        self.assertEqual(classify_bmi(18.5), "Normal weight")
        self.assertEqual(classify_bmi(24.99), "Normal weight")

    def test_overweight(self) -> None:
        self.assertEqual(classify_bmi(25), "Overweight")
        self.assertEqual(classify_bmi(29.99), "Overweight")

    def test_obese(self) -> None:
        self.assertEqual(classify_bmi(30), "Obese")

    def test_invalid_values(self) -> None:
        with self.assertRaises(ValueError):
            calculate_bmi(0, 1.75)
        with self.assertRaises(ValueError):
            calculate_bmi(70, 0)


if __name__ == "__main__":
    unittest.main()
