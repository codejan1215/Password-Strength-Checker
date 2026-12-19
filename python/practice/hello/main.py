"""
Password Strength Checker
"""

def has_uppercase(password) -> bool:
    """Check if the password contains at least one uppercase letter."""
    for char in password:
        if char.isupper():
            return True
    return False

def has_lowercase(password) -> bool:
    """Check if the password contains at least one lowercase letter."""
    for char in password:
        if char.islower():
            return True
    return False

def has_min_length(password) -> bool:
    return len(password) >= 8

def has_digit(password) -> bool:
    """Check if the password contains at least one digit."""
    for char in password:
        if char.isdigit():
            return True
    return False

def has_special(password) -> bool:
    """Check if the password contains at least one special character."""
    for char in password:
        if not char.isalnum():
            return True
    return False

def calculate_score(password) -> int:
    """Calculate the strength score of the password."""
    score = 0
    if has_uppercase(password):
        score += 1
    if has_lowercase(password):
        score += 1
    if has_min_length(password):
        score += 1
    if has_digit(password):
        score += 1
    if has_special(password):
        score += 1
    return score

def get_rating(score) -> str:
    """Get the rating based on the strength score."""
    if score == 5:
        return "Very Strong"
    elif score == 4:
        return "Strong"
    elif score == 3:
        return "Moderate"
    else:
        return "Weak"

def main():
    while True:
        password = input("Enter a password (or 'quit' to exit): ")
        if password.lower() == 'quit':
            print("Goodbye!")
            break
        score = calculate_score(password)
        rating = get_rating(score)
        print(f"Password Strength: {rating}")
        print(f"Score: {score}/5")

if __name__ == "__main__":
    main()