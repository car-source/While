print("=== Password Entry Simulator ===")

password = "pythonuser1254_"

attempts = 0

user_input = input("Enter your password: ")

while user_input != password and attempts < 2:
    print("Incorrect password, try again!")
    attempts += 1
    user_input = input("Enter your password: ")

if user_input == password:
    print("Access Granted, you've logged in.")
else:
    print("Access has been denied, please try again later.")

