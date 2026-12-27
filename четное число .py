
def chetnie(numbers):
    even_numbers = []
    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)

    print(even_numbers)
    print(len(even_numbers))
chetnie([17, -4, 32, 8, 32, 0, 15])
chetnie([1])