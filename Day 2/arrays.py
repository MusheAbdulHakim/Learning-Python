
first = [12,43,546,6,787,89]
second = ['first','second','third']

second[2] = 390
second.append(9023)

#id(second[0]),id(second[1])

ls = second

# test = id(first) - id(second)

multi_list = [
    ['a','b','c'],
    [1,2,3,4,5,6],
    ["da",'bas',32,90],
]

# print(id(ls)== id(second), test)

# print(len(multi_list[-1]))

# a,b = 0,1
# while a <10:
#     print(a)
#     a, b = b, a+b

a = 0
b = 1
while a<10:
    print(a)
    # a = b
    b += a
    # a, b = b, a+b