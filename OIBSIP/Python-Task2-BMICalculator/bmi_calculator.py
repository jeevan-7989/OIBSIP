import sys


def calculate_bmi(weight_kg: float, height_m: float) -> float:
    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")
    if height_m <= 0:
        raise ValueError("Height must be greater than zero.")
    return weight_kg / (height_m * height_m)


def classify_bmi(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal weight"
    if bmi < 30:
        return "Overweight"
    return "Obese"


def read_positive_float(prompt: str) -> float:
    while True:
        value = input(prompt).strip()
        try:
            number = float(value)
        except ValueError:
            print("Please enter a valid numeric value.")
            continue

        if number <= 0:
            print("Value must be greater than zero.")
            continue
        return number


def main() -> int:
    print("BMI Calculator")
    print("--------------")

    weight = read_positive_float("Enter weight in kilograms (kg): ")
    height = read_positive_float("Enter height in meters (m): ")

    bmi = calculate_bmi(weight, height)
    category = classify_bmi(bmi)

    print(f"\nBMI: {bmi:.2f}")
    print(f"Category: {category}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
