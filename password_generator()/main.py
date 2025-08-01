import string
import random

def create_password(size):
    if size < 4:
        print("Password must be at least 4 characters long for better security strength.")
        return ""

    # Character pools
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    nums = string.digits
    special = string.punctuation

    # Start with one guaranteed character from each set
    initial_chars = [
        random.choice(lower),
        random.choice(upper),
        random.choice(nums),
        random.choice(special)
    ]

    # Pool of all characters
    character_pool = lower + upper + nums + special

    # Generate remaining characters randomly
    remaining_chars = random.choices(character_pool, k=size - 4)

    # Combine all parts of password
    full_password = initial_chars + remaining_chars

    # Shuffle to make it unpredictable
    random.shuffle(full_password)

    # Join characters to form final password string
    return ''.join(full_password)

# Ask user for password length
try:
    length = int(input("Enter the desired password length: "))
    generated = create_password(length)
    if generated:
        print("Your secure password is:", generated)
except ValueError:
    print("Invalid input. Please enter a number.")
