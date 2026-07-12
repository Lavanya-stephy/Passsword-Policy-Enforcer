# 🔐 Password Policy Enforcer

A Python-based Password Policy Enforcer that validates password strength against predefined security policies, calculates a password strength score, detects whether the username is present in the password, and can generate strong passwords that satisfy the required security rules.

## 📌 Features

- ✅ Validates password based on security policies
- ✅ Checks minimum password length
- ✅ Detects uppercase letters
- ✅ Detects lowercase letters
- ✅ Detects digits (0-9)
- ✅ Detects special characters
- ✅ Checks if the username is included in the password
- ✅ Calculates a password strength score
- ✅ Classifies the password based on its strength
- ✅ Generates a strong random password on request
- ✅ Interactive Command Line Interface (CLI)

## 🛠 Technologies Used

- Python 3
- Regular Expressions (Regex)
- Python `re` module
- Python `random` module
- Python `string` module

## 📂 Project Structure

```
Password-Policy-Enforcer/
│
├── cli_app.py
├── README.md
└── adv_PPE_8.py
```

## 🚀 Installation

Clone the repository:

```bash
git clone <repository-url>
```

Move into the project directory:

```bash
cd Password-Policy-Enforcer
```

Run the application:

```bash
python cli_app.py
```

## 💻 Sample Output

```
Welcome to PASSWORD POLICY ENFORCER!!

Enter password: Password123
Enter username(optional): john

✔ Contains uppercase letter
✔ Contains lowercase letter
✔ Contains digit
❌ Password must contain a special character

Password Strength Score: 0.82 (Strong)

Want me to generate password? (yes/no): yes

Generated Password:
Pg2)iIa{S.Lk
```

## 📈 Learning Outcomes

This project helped me learn:

- Regular Expressions (Regex)
- Password validation techniques
- Password security best practices
- String manipulation in Python
- Random password generation
- Building interactive CLI applications

## 📜 License

This project is developed for educational purposes.