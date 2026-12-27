def big(numbers):
    
    maximum = numbers[0]

    for number in numbers:
        if number > maximum:
            maximum = number

    for i in range(len(numbers)):
        if numbers[i] == maximum:
            print("Максимум:", maximum)
            print("Индекс:", i)
            break

big([17, -4, 32, 8, 32, 0, 15])
big([7])