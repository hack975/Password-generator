# 🔐 Secure Password Generator (Python)

## 📌 Overview
This is a Python-based Secure Password Generator that creates strong, random, and memorable passwords using cryptographic-grade randomness. It also includes a password strength checker and a command-line interface (CLI) for flexible usage.

The project demonstrates secure coding practices and practical use of Python standard libraries for real-world security applications.

---

## 🚀 Features

### 🔑 Secure Password Generation
- Cryptographically secure passwords using `secrets` module
- Customizable password length
- Option to include/exclude:
  - Uppercase letters
  - Lowercase letters
  - Numbers
  - Special characters
- Option to exclude ambiguous characters (e.g., `l, 1, I, O, 0`)

### 🧠 Memorable Password Generator
- Generates word-based passwords (e.g., `river-moon-storm42`)
- Uses random word selection for readability
- Adds optional numeric suffix for extra security

### 🔍 Password Strength Checker
- Analyzes password strength (0–100 score)
- Evaluates:
  - Length
  - Character variety
  - Use of digits
  - Use of special characters
- Provides improvement feedback

### 💻 Command-Line Interface (CLI)
- Fully interactive terminal-based usage
- Supports arguments for flexible password generation

---

## 🛠️ Technologies Used
- Python 3
- random module
- string module
- secrets module (cryptographic security)
- argparse (command-line interface)

---

## 📂 Project Structure
