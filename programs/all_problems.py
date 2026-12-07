import os
import pandas as pd
import numpy as np
import decimal

 # converting int to decimal
""" integer = 10
print(decimal.Decimal(integer))
print(type(decimal.Decimal(integer))) """

# Counting Vowels

""" vowel = ['a','e','i','o','u']
word = "aeiou"
count = 0

for charachter in word:
    if charachter in vowel:
        count += 1
print(count) """

# counting consonants

""" vowel = ['a','e','i','o','u']
word = "Niranjan"
count = 0

for char in word:
    if char not in vowel:
        count += 1
print(count) """

#Counting no of occurances of a character in string

word = "niranjan"
""" character = "a"
count = 0

for i in word:
    if i == character:
        count += 1
print(count) """

# Fibonacci Series

""" fib = [0,1]
n=5
for i in range(n):
    fib.append(fib[-1] + fib[-2])
print(','.join(str(e) for e in fib)) """

# max Number in a list

num_list = [1,2,3,4,5,6,7,8,9,9]
max = num_list[0]
for num in num_list:
    if max < num:
        max = num
print(max)