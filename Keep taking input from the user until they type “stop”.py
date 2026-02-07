# Task 6: Keep taking input until the user types "stop"
while True:
    data = input("Type something (type 'stop' to end): ")
    if data.lower() == "stop":
        print("Stopping...")
        break
    print(f"You entered: {data}")