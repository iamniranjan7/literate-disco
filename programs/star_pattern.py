#printing in same line

# print(" ", sep=" ", end=" * ")

# print(" ")

# i = 1
# while i<5:
#     print(f" {i}", sep ="*",end = "*") 
#     i += 1
    

# Printing simple Star triangle

n = 5

for i in range(1,n+1):
    for j in range(1,i+1):
        print("*" ,end=" ")
    print()

# Printing simple Inverted Star Triangle

for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*", end=" ")
    print()
    

