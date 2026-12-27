def srednee(grades):
    total = 0
    for grade in grades:
        total = total + grade
    average = total / len(grades)
    print(f"{average:.2f}")

srednee([5, 4, 3, 5, 5, 4, 2])
srednee([9,7,4,2,8])
srednee([9])