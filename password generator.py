import random
import string
def generate_password(length, complexity):
    if complexity == "1":
        characters = string.ascii_letters
    elif complexity == "2":
        characters = string.ascii_letters + string.digits
    elif complexity == "3":
        characters = string.ascii_letters + string.digits + string.punctuation
    else:
        return "Invalid choice!"
    password = ""
    for i in range(length):
        password += random.choice(characters)
    return password
while True:
    print("\n===== PASSWORD GENERATOR =====")
    print("1. Letters Only")
    print("2. Letters and Numbers")
    print("3. Strong Password")
    print("4. Exit")
    choice = input("\nEnter your choice: ")
    if choice == "4":
        print("Thank you for using Password Generator!")
        break
    elif choice in ["1", "2", "3"]:
        try:
            length = int(input("Enter password length: "))
            if length <= 0:
                print("Password length must be greater than zero!")
                continue
            password = generate_password(length, choice)
            print("\nGenerated Password:", password)
        except ValueError:
            print("Please enter a valid number!")
    else:
        print("Invalid choice! Please try again.")