from itertools import product,repeat

# first_input = input('').strip()
# second_input = input('').strip()


first_input = "1 2"
second_input = "3 4"

casted_first_input = [int(i) for i in first_input.split()]
casted_second_input= [int(i) for i in second_input.split()]

result = product(casted_first_input ,casted_second_input)

for i in result:
    print(i, end=' ')
print()