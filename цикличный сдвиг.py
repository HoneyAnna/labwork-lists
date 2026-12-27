numbers=[1,2,3,4]
def sdvig(numbers):

    last=numbers[-1] #последний элемент 
    others=numbers[:-1] #взять все элементы кроме последнего 
    new_numbers=[last] + others
    print("новый список", new_numbers)

    for i in range (len(numbers)//2):
        r=len(numbers)-1-i
        numbers[i], numbers[r] = numbers[r] , numbers[i]
    print("перестановка списка внутри", numbers)
sdvig([1,2,3,4])
sdvig([3])


