# Random Password Generator

A beginner-level Python command-line tool that generates cryptographically secure random passwords.

## Features

- User-defined password length with an 8-character minimum
- Optional uppercase, lowercase, numbers, and symbols
- At least one character from every selected character type
- Password strength indicator
- Input validation

## Run

```powershell
python password_generator.py
```

Example:

```text
Password length (minimum 8): 12
Include uppercase letters? (y/n): y
Include lowercase letters? (y/n): y
Include numbers? (y/n): y
Include symbols? (y/n): y
```

## Test

```powershell
python -m unittest -v
```
