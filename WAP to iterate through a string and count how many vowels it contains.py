# Task 2: Count vowels (a, e, i, o, u) in a string
text = input("Enter a string: ").lower()
vowels = "aeiou"
count = 0

for char in text:
    if char in vowels:
        count += 1

print(f"Number of vowels: {count}")