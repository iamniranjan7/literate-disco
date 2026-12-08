

# Building a pyramid 


def star_pyramid(rows):
    rows = 5
    for i in range(0,rows):
        spaces = " "* (rows-i)
        stars = "*" * (2 * i - 1)
        print(spaces,stars)

star_pyramid(5)


