def password_strength(password):
    strength = 0
    remarks = ""

    # Length check
    if len(password) >= 8:
        strength += 1
    else:
        remarks += "Password too short. "

    # Check for digits
    if any(char.isdigit() for char in password):
        strength += 1
    else:
        remarks += "Add numbers. "

    # Check for uppercase letters
    if any(char.isupper() for char in password):
        strength += 1
    else:
        remarks += "Add uppercase letters. "

    # Check for lowercase letters
    if any(char.islower() for char in password):
        strength += 1
    else:
        remarks += "Add lowercase letters. "

    # Check for special characters
    special_chars = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"
    if any(char in special_chars for char in password):
        strength += 1
    else:
        remarks += "Add special characters. "

    # Strength evaluation
    if strength == 5:
        return "Strong Password"
    elif strength >= 3:
        return "Moderate Password" + remarks
    else:
        return "Weak Password" + remarks


# user input
password = input("Enter your password: ")
print("password strength:",password_strength(password))
