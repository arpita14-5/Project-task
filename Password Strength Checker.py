import re

def check_password_strength(password):
    conditions = [
        len(password) >= 8,
        re.search(r"[A-Z]", password),
        re.search(r"[a-z]", password),
        re.search(r"\d", password),
        re.search(r"[!@#$%^&*]", password)
    ]

    score = sum(bool(c) for c in conditions)

    if score == 5:
        return "Strong"
    elif score >= 3:
        return "Medium"
    else:
        return "Weak"

if __name__ == "__main__":
    # Sample passwords to test
    test_passwords = [
        "password",        # Weak
        "Password123",     # Medium
        "Pass123!",        # Medium
        "StrongPass123!",  # Strong
        "weak",            # Weak
        "P@ssw0rd2023"     # Strong
    ]
    
    print("Password Strength Checker Results:")
    for pwd in test_passwords:
        strength = check_password_strength(pwd)
        print(f"'{pwd}': {strength}")
