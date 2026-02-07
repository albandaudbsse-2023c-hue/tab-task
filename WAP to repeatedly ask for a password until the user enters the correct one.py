# Task 5: Repeatedly ask for a password
correct_password = "python_pro_2026"
user_input = ""

while user_input != correct_password:
    user_input = input("Enter the password: ")
    if user_input != correct_password:
        print("Incorrect! Try again.")

print("Access Granted!")