grades = [5, 4, 3, 5, 5, 4, 2]
total = 0

for grade in grades:
    total = total + grade

average = total / len(grades)

print(f"{average:.2f}")