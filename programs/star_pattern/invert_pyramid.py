

def inv_pyr(rows):
    row = 5
    for i in range(0,row-1):
        spaces = " " * (row-i)
        stars = "*" * ( 2*i -1)
        print(spaces,stars)        
inv_pyr(5)