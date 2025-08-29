import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    if len(password) >= 8:
        strength += 1
    if re.search(r"[A-Z]", password):
        strength += 1
    if re.search(r"[a-z]", password):
        strength += 1
    if re.search(r"[0-9]", password):
        strength += 1
    if re.search(r"[@$!%*?&]", password):
        strength += 1

    if strength == 5:
        remarks = "Strong 💪"
    elif 3 <= strength < 5:
        remarks = "Medium ⚠️"
    else:
        remarks = "Weak ❌"

    return remarks

# --- Main program ---
password = input("Enter a password to check: ")
print("Password strength:", check_password_strength(password))
