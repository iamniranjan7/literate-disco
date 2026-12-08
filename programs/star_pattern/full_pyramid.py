

def inv_pyr(rows: int = 5   ):
    row = 5
    for i in range(rows,0,-1):
        spaces = " " * (row-i)
        stars = "*" * ( 2*i -1)
        print(spaces,stars)
    for i in range(2,rows+1):
        spaces = " " * (row-i)
        stars = "*" * ( 2*i -1)
        print(spaces,stars)     
            
inv_pyr(5)