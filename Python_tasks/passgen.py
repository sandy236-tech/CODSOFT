import random

def custom_char_pool():
    # Creating character sets manually using ASCII values
    lowercase = [chr(i) for i in range(97, 123)]     # a-z
    uppercase = [chr(i) for i in range(65, 91)]      # A-Z
    digits = [chr(i) for i in range(48, 58)]         # 0-9
    # Symbols: ASCII 33-47 and 58-64
    symbols = [chr(i) for i in range(33, 48)] + [chr(i) for i in range(58, 65)]

    # Combine all characters into one list
    all_chars = lowercase + uppercase + digits + symbols
    return lowercase, uppercase, digits, symbols, all_chars

def generate_strong_password(length):
    if length < 4:
        print("❌ Password length must be at least 4 characters!")
        return ""

    # Get all character sets
    lower, upper, digit, symbol, all_chars = custom_char_pool()

    # Ensure at least one character from each category
    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digit),
        random.choice(symbol)
    ]

    # Add the remaining characters randomly
    for _ in range(length - 4):
        password.append(random.choice(all_chars))

    # Shuffle the password so order is unpredictable
    random.shuffle(password)

    # Join list into a string and return
    return ''.join(password)

# Main program
try:
    user_length = int(input("🔹 Enter desired password length: "))
    final_password = generate_strong_password(user_length)
    if final_password:
        print("✅ Your Secure Password:", final_password)
except ValueError:
    print("❌ Invalid input! Please enter a valid number.")
