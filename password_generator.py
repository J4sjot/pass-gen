"""Simple password generator for beginners."""

import secrets
import string

# Create the pool of characters for the password.
# We include uppercase letters, lowercase letters, digits, and punctuation symbols.
characters = string.ascii_letters + string.digits + string.punctuation

# Ask the user for the desired password length.
while True:
    password_length = input("Enter the password length (for example, 12): ")
    if password_length.isdigit():
        password_length = int(password_length)
        if password_length > 0:
            break
        print("Please enter a number greater than 0.")
    else:
        print("Please enter a valid number.")

# Use the secrets module to generate a secure random password.
password = "".join(secrets.choice(characters) for _ in range(password_length))

# Print the generated password for the user.
print("Your secure password is:", password)
