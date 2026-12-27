import secrets
import string


UPPERCASE = string.ascii_uppercase
LOWERCASE = string.ascii_lowercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+[]{}:,.?"


def generate_password(
    length: int,
    include_uppercase: bool = True,
    include_lowercase: bool = True,
    include_digits: bool = True,
    include_symbols: bool = True,
) -> str:
    if length < 8:
        raise ValueError("Password length must be at least 8 characters.")

    groups = []
    character_pool = ""

    if include_uppercase:
        groups.append(UPPERCASE)
        character_pool += UPPERCASE
    if include_lowercase:
        groups.append(LOWERCASE)
        character_pool += LOWERCASE
    if include_digits:
        groups.append(DIGITS)
        character_pool += DIGITS
    if include_symbols:
        groups.append(SYMBOLS)
        character_pool += SYMBOLS

    if not groups:
        raise ValueError("Select at least one character type.")

    password = [secrets.choice(group) for group in groups]
    password.extend(secrets.choice(character_pool) for _ in range(length - len(password)))

    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def password_strength(password: str) -> str:
    score = sum(
        (
            any(character.isupper() for character in password),
            any(character.islower() for character in password),
            any(character.isdigit() for character in password),
            any(not character.isalnum() for character in password),
            len(password) >= 12,
            len(password) >= 16,
        )
    )

    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Medium"
    return "Strong"


def read_yes_no(prompt: str) -> bool:
    while True:
        answer = input(prompt).strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please enter y or n.")


def main() -> int:
    print("Random Password Generator")
    print("-------------------------")

    while True:
        try:
            length = int(input("Password length (minimum 8): ").strip())
            if length < 8:
                print("Password length must be at least 8.")
                continue
            break
        except ValueError:
            print("Please enter a whole number.")

    include_uppercase = read_yes_no("Include uppercase letters? (y/n): ")
    include_lowercase = read_yes_no("Include lowercase letters? (y/n): ")
    include_digits = read_yes_no("Include numbers? (y/n): ")
    include_symbols = read_yes_no("Include symbols? (y/n): ")

    try:
        password = generate_password(
            length,
            include_uppercase,
            include_lowercase,
            include_digits,
            include_symbols,
        )
    except ValueError as error:
        print(error)
        return 1

    print(f"\nGenerated password: {password}")
    print(f"Strength: {password_strength(password)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
