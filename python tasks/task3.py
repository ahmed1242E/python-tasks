import random
import string

def generate_password(length):
    if length < 4:
        raise ValueError("Password length should be at least 4 to include all character types.")
    
    # Character sets
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    specials = string.punctuation

    # Ensure at least one of each type
    password_chars = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(specials)
    ]
    
    # Fill remaining length
    all_chars = uppercase + lowercase + digits + specials
    password_chars += random.choices(all_chars, k=length - 4)

    # Shuffle to avoid predictable positions
    random.shuffle(password_chars)

    return ''.join(password_chars)

# Main program
try:
    length = int(input("Enter password length: "))
    password = generate_password(length)
    print("Generated Password:", password)
except ValueError as e:
    print("Error:", e)