# import random
# import string
# print("="*45)
# print("PASSWORD GENERATOR")
# print("="*45)
# letters=string.ascii_letters
# numbers=string.digits
# symbols=string.punctuation

# all_characters=letters+numbers+symbols
# while True:
#   try:
#     length=int(input("\nEnter password length(minimum 4):"))
#     if length < 4:
#       print("Password must be at least 4 characters long.")
#       continue

#     password=""

#     password += random.choice(letters)
#     password += random.choice(numbers)
#     password += random.choice(symbols)

#     for _ in range(length - 3):
#       password +=random.choice(all_characters)
#     password = list(password)
#     random.shuffle(password)
#     password = "".join(password)
#     print("\n Geneerated Password:")
#     print(password)

#   except ValueError:
#     print("Please enter a valid number.")
#     continue

#   again = input("\nGenerate another password? (y/n): ").lower()

#   if again !="y":
#     print("\n Thanks for using Password Generator!")
#     break

import random
import string

print("=" * 45)
print("🔐 PASSWORD GENERATOR")
print("=" * 45)

letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

all_characters = letters + numbers + symbols

while True:
    try:
        length = int(input("\nEnter password length (minimum 4): "))

        if length < 4:
            print("❌ Password must be at least 4 characters long.")
            continue

        password = ""

        # Ensure at least one character from each category
        password += random.choice(letters)
        password += random.choice(numbers)
        password += random.choice(symbols)

        # Fill the remaining length
        for _ in range(length - 3):
            password += random.choice(all_characters)

        # Shuffle the password
        password = list(password)
        random.shuffle(password)
        password = "".join(password)

        print("\n✅ Generated Password:")
        print(password)

    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    again = input("\nGenerate another password? (y/n): ").lower()

    if again != "y":
        print("\n👋 Thanks for using Password Generator!")
        break


