marks = []
for i in range(1, 6):
    score = float(input(f"Enter marks for subject {i}: "))
    marks.append(score)
total = sum(marks)
percentage = (total / 500) * 100
print(f"Total Marks: {total}/500")
print(f"Percentage: {percentage}%")