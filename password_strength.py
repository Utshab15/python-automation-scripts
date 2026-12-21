"""
Password Strength Checker - length + character variety + common patterns.

Usage:
    python password_strength.py "MyP@ssw0rd"
    python password_strength.py          (asks for input)
"""

import re
import sys

COMMON = {"password", "123456", "12345678", "qwerty", "admin", "letmein", "iloveyou", "welcome", "abc123"}
LEVELS = ["Very weak", "Weak", "Okay", "Good", "Strong", "Very strong"]


def check(password: str):
    score, tips = 0, []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("use at least 8 characters")
    if len(password) >= 12:
        score += 1
    if re.search(r"[a-z]", password) and re.search(r"[A-Z]", password):
        score += 1
    else:
        tips.append("mix upper and lower case")
    if re.search(r"\d", password):
        score += 1
    else:
        tips.append("add a number")
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        tips.append("add a symbol like !@#$%")
    if password.lower() in COMMON:
        score = 0
        tips.append("this is a very common password")
    if re.search(r"(.)\1{2,}", password):
        score -= 1
        tips.append("avoid repeated characters")

    return LEVELS[max(0, min(score, 5))], tips


if __name__ == "__main__":
    pwd = sys.argv[1] if len(sys.argv) > 1 else input("Password: ")
    level, tips = check(pwd)
    print(f"Strength: {level}")
    for tip in tips:
        print(f" - {tip}")
