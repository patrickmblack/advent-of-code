# Advent of Code Day 1 - Part One and Two Solution
from collections import Counter
import math

numbers = []
top_common_keys = []
least_common = []

with open('D:\\Users\\Patrick\\Documents\\CS\\Advent of Code\\Day 1\\input.txt','rt') as input_text:
    num = input_text.readlines()

for i in num:
    numbers.append(int(i))
    
top_common = Counter(numbers).most_common(3)
least_comm = Counter(numbers).most_common()[:-3-1:-1]
#print(least_comm)

for i in top_common:
    top_common_keys.append(i[0])
    
print("The solution to Advent of Code Day 1 Part 1 is: " + str(math.prod(top_common_keys)))

for j in least_comm:
    least_common.append(j[0])

#print(least_common)
print("The solution to Advent of Code Day 1 Part 2 is: " + str(math.prod(least_common)))


# https://stackoverflow.com/questions/13840379/how-can-i-multiply-all-items-in-a-list-together-with-python
# https://docs.python.org/3/library/collections.html#collections.Counter