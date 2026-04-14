import re

def check_password_strength(password):
    score = 0

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        print("❌ Password should be at least 8 characters long")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        print("❌ Add at least one uppercase letter")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        print("❌ Add at least one lowercase letter")

    # Number
    if re.search(r"[0-9]", password):
        score += 1
    else:
        print("❌ Add at least one number")

    # Special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        print("❌ Add at least one special character")

    # Strength result
    print("\n🔎 Password Strength:")

    if score <= 2:
        print("🔴 Weak")
    elif score == 3 or score == 4:
        print("🟡 Medium")
    else:
        print("🟢 Strong")


# Run program
password = input("Enter your password: ")
check_password_strength(password)
