import random
import string
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password
print("================================")
print("       PASSWORD GENERATOR")
print("================================")

length = int(input("Enter password length: "))

if length < 4:
    print("Password length must be at least 4.")
else:
    password = generate_password(length)
    print("\nGenerated password:")
    print(password)
    print("================================")
print("       PASSWORD GENERATOR")
print("================================")

while True:
    try:
        length = int(input("\nEnter password length: "))

        if length < 4:
            print("Password length must be at least 4.")
            continue

        password = generate_password(length)

        print("\nGenerated password:")
        print(password)

        choice = input("\nGenerate another? (y/n): ").lower()

        if choice != "y":
            print("\nThanks for using the Password Generator!")
            break

    except ValueError:
        print("Please enter a valid number.")
        