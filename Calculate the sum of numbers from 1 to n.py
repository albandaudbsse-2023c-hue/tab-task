# Task 7: Calculate sum from 1 to n
n = int(input("Enter a number (n): "))
total_sum = 0
counter = 1

while counter <= n:
    total_sum += counter
    counter += 1

print(f"The sum of numbers from 1 to {n} is: {total_sum}")