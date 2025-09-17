import re

def check_password_strength(password):
    # Initialize score
    score = 0
    remarks = []

    # Criteria checks
    if len(password) >= 8:
        score += 1
    else:
        remarks.append("Password should be at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        remarks.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        remarks.append("Add at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        remarks.append("Add at least one number.")

    if re.search(r"[@$!%*?&]", password):
        score += 1
    else:
        remarks.append("Add at least one special character (@, $, !, %, *, ?, &).")

    # Strength levels
    if score == 5:
        strength = "Very Strong"
    elif score == 4:
        strength = "Strong"
    elif score == 3:
        strength = "Medium"
    elif score == 2:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return strength, remarks


def main():
    password = input("Enter your password: ")
    strength, remarks = check_password_strength(password)

    print("\nPassword Strength:", strength)
    if remarks:
        print("Suggestions to improve:")
        for r in remarks:
            print("-", r)


if __name__ == "__main__":
    main()
