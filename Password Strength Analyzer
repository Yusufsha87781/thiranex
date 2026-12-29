import re

COMMON = {"password", "123456", "12345678", "qwerty", "admin"}

def check_password(p):
    rules = {
        "8+ characters": len(p) >= 8,
        "lowercase letter": re.search(r"[a-z]", p),
        "uppercase letter": re.search(r"[A-Z]", p),
        "number": re.search(r"\d", p),
        "symbol": re.search(r"[^a-zA-Z0-9]", p),
    }
    score = sum(bool(ok) for ok in rules.values())

    if p.lower() in COMMON or len(p) < 8 or score <= 2:
        strength = "Weak"
    elif score < 5:
        strength = "Medium"
    else:
        strength = "Strong"

    print(f"Strength: {strength} ({score}/5)")
    for name, ok in rules.items():
        if not ok:
            print(f"  Missing: {name}")

check_password(input("Enter password: "))
