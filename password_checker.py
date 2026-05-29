import string
# EDIT 1: Changed from random to secrets for cryptographically secure random selection
import secrets
import sys

# Force UTF-8 encoding for Windows consoles to support emojis
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

def get_user_input():
    # Purpose: Asks user for length and character preferences, returns all 4 values
    while True:
        length_input = input("How long should the password be? (Enter a number): ")
        try:
            length = int(length_input)
            break
        except ValueError:
            print("Error: Please enter a valid number.")

    has_letters = input("Should it contain letters? (y/n): ").strip().lower()
    has_numbers = input("Should it contain numbers? (y/n): ").strip().lower()
    has_symbols = input("Should it contain symbols? (y/n): ").strip().lower()
    
    return length, has_letters, has_numbers, has_symbols


def validate_input(length, has_letters, has_numbers, has_symbols):
    # Purpose: Validates the user inputs to ensure they are safe and logical
    if length <= 0:
        return "Error: Length must be greater than 0!"
    if has_letters != 'y' and has_numbers != 'y' and has_symbols != 'y':
        return "Error: Select at least one character type!"
    return "ok"


def generate_password(length, pool, has_letters, has_numbers, has_symbols):
    # Purpose: Builds and returns the final password string using guaranteed characters and random choice
    required = []
    
    # 1. Force at least 1 of each selected type first
    # EDIT 2: Replaced random.choice() with secrets.choice() for security-sensitive selection
    if has_letters == 'y':
        required.append(secrets.choice(string.ascii_uppercase))
    if has_numbers == 'y':
        required.append(secrets.choice(string.digits))
    if has_symbols == 'y':
        required.append(secrets.choice(string.punctuation))
        
    remaining = length - len(required)
    
    password_list = required.copy()
    
    # 2. Fill remaining slots from full pool randomly
    if remaining > 0:
        for _ in range(remaining):
            # EDIT 3: Replaced random.choice() with secrets.choice() for security-sensitive selection
            password_list.append(secrets.choice(pool))
    else:
        # If the requested length is less than the number of required characters,
        # we truncate it to fit the length to avoid exceeding the requested limit
        password_list = required[:length]
        
    # 3. Shuffle the whole list so required chars don't always appear at the start
    # EDIT 4: Use standard shuffle for shuffling (not cryptographic, just deterministic order)
    import random as rand_module
    rand_module.shuffle(password_list)
    
    # 4. Join into final string
    return ''.join(password_list)


def generate_multiple(count, length, pool, has_letters, has_numbers, has_symbols):
    # Purpose: Generates a specified number of passwords and prints them
    print("\n========================================")
    print("✅ Your Generated Passwords:")
    print("========================================")
    for i in range(count):
        pwd = generate_password(length, pool, has_letters, has_numbers, has_symbols)
        print(f"  {i+1}. {pwd}")
    print("========================================")
    print(f"🔐 Length   : {length}")
    print(f"🧩 Pool     : {len(pool)} characters")
    print("========================================")


def main():
    # Purpose: Main program flow coordinating all functions
    print("Welcome to the Python Password Requirement Checker!")
    print("Let's define what your ideal password should look like.\n")
    
    while True:
        length, has_letters, has_numbers, has_symbols = get_user_input()
        status = validate_input(length, has_letters, has_numbers, has_symbols)
        
        if status == "ok":
            break
        else:
            print(f"\n{status}")
            print("  Invalid input! Let's try again...")
            print("─────────────────────────────────")
            print("  Enter your preferences again:\n")
            
    while True:
        count_input = input("How many passwords do you want? → ")
        try:
            count = int(count_input)
            if count >= 1:
                break
            else:
                print("Error: Number must be at least 1.")
        except ValueError:
            print("Error: Please enter a valid number.")
            
    # Build character pool
    character_pool = ""
    if has_letters == 'y':
        character_pool += string.ascii_letters
    if has_numbers == 'y':
        character_pool += string.digits
    if has_symbols == 'y':
        character_pool += string.punctuation
        
    # Re-generate loop
    while True:
        generate_multiple(count, length, character_pool, has_letters, has_numbers, has_symbols)
        
        regen = input("\n🔁 Generate again with same settings? (y/n) → ").strip().lower()
        if regen == 'n':
            print("Exiting generator. Goodbye!")
            break
        elif regen != 'y':
            print("Exiting generator. Goodbye!")
            break

if __name__ == "__main__":
    main()
