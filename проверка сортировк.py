
def proverka (number):
    
     
    is_sorted=True
    for i in range(len(number)-1 ):
        if number[i]>number[i+1]:
            is_sorted=False 
            break 
    if is_sorted==True:
        print(number,"-отсортирован")   
    else:
        print(number , "- не отсортирован")
proverka([1,3,3,7,9])
proverka([2,5,4,8])
proverka([6])
