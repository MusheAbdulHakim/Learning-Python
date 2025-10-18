
def cheese(kind, *k): 
    print("The kind is going to be: ",kind)

    for arg in k:
        print(arg)


# cheese("Big", "This is going to be the bigger type","masaka")

# keyword argument
def checkingAgain(arg, /):
    print("Testing", arg)


# Positional arguments
def second(*, arg): 
    print("checking Arg: ", arg)


def joinThem(*arg, sept=','):
    return sept.join(arg)

# checkingAgain("Another one")
# second(arg="Testing",arg="againother",arg="ldsalk")


# def createList(*args):
#     result = []
#     if args is None:
#         return result
#     for item in args:
#         result.append(item)
#     return result

# print(createList(3, 90, 32))
# print(createList(33, 940, 32))


def unpack(name, age=18, gender='Male'):
    print(f"Hello {name}. You said you are now {age} years old and you're a {gender} right?")



## Unpackaging
# dictiona = {"name": "Mushe Abdul-Hakim","age": 20, 'gender': 'Male'}
# unpack(**dictiona)


def square(x,y):
    return lambda x,y: x*y

listing = [(1, 'one'), (2, 'two'), (3, 'three'), (4, 'four')]

# listing.sort(key=lambda key: key[1])
# print(listing[0][1]) #one

# for item in range(len(listing)):
#     print(item)

# for key,val in listing:
#     print(key)


def typing(param: str)-> str:
    """
    checking function annotations
    """
    return param

# print(typing.__annotations__)


## Data structures
a = [1,3,4,5,6]
# a.extend("Testing")
# a.append("Testing")
# print("Length: ",len(a))
# a.insert(1,"Testing")
# print(a)
# a.remove(6)
# a.pop(1)
# del a[1]
# a.index(3,2)

# print(a.pop())


stack = [1,2,3,4,5,6,7]

## add to stack
# stack.append(8)
# stack.append(9)
# stack.append(10)
# print(stack)

# print(stack.pop()) ## modify and remove item from stack

# print(stack)


## Square list
# data = []

# for i in range(10):
#     data.append(i**2)

# print(data)


## Squares using list comprehension
# sqaures = [i**2 for i in range(10)]
# print(sqaures)

# squares = list(map((lambda i:i**2),range(10)))
# print(squares)

# comp = [(x,y) for x in [1,2,4] for y in [5,2,5,6,3] if x != y]
# print(comp)
# print(abs(5.5))


# tup = (('a',[39,0,2]), 'b','c')
# print(tup)


# set_ = set({'1','da','d',4})
set_ = {'1','da','d',4}
# dasd = {'1','da','d',4}
# print(dasd)


ditc_ = {"name": "John Doe",'age': 100, 'gender': 'M'}

keys = ditc_.keys()
values = ditc_.values()

# print(sorted(ditc_))
a = set('abracadabra')
alpha = {'a', 'r','a', 'b','z', 'c', 'd'}
# print([{i:v} for i,v in enumerate('abracadabra')])
# print(dict((i,v) for i,v in enumerate('abracadabra')))

# both = a | alpha
# print(a ^ alpha)

# print(list(zip('abracadabra')))

questions = ['name', 'quest', 'favorite color','best']

answers = ['lancelot', 'the holy grail', 'blue',"est"]

# print(list(zip(questions, answers)))
# print(range(1,10,2), list(reversed(range(0,10,2))))
# print((1, 2, 3) < (1, 2, 4))
# print((1, 2, 3, 4) < (1, 2, 4))
print((1, 2)< (1, 2, -1))
