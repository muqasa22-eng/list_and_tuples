marks = [78, 92, 65, 88, 54]

# Calculate total
total = sum(marks)
print("Total:", total)

# Calculate average
average = total / len(marks)
print("Average:", average)

# Find highest marks
print("Highest:", max(marks))

# Find lowest marks
print("Lowest:", min(marks))

# Count marks above 70
count = 0

for mark in marks:
    if mark > 70:
        count += 1

print("Above 70:", count)