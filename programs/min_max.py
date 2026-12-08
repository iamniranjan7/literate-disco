#Finding minimum and max number in a list


numlist=[-24,0,1,2,3,4,56,32,34,99,100,9999]

def max_number():
    max = numlist[0]
    for i in numlist:
        if i > max:
            max = i
    return max
def min_number():
    min = numlist[0]
    for i in numlist:
        if i<min:
            min = i
    return min
print(max_number())
print(min_number())

