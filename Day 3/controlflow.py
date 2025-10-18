
# name = input("what is your name: ").strip()
# gender = input("Gender: ").strip()

# # split = name.split()
# print(f"So {name.upper()} is a {gender}")


# x = float(input("What is the value of x: ").strip())
# operation = input("Enter the operation. Eg: +, -, *, /, %: ").strip()
# y = float(input("What is the value of y: ").strip())

# statement = f"Result of {x} {operation} {y} is: "
# if operation == '+':
#     print(statement, (x+y))
# elif operation == '-':
#     print(statement,(x-y))
# elif operation == '*':
#     print(statement, (x*y))
# elif operation == '/':
#     print(statement+ (x/y))
# elif operation == '%':
#     print(statement+ (x%y))

# else: 
#     print("Unsupported operation: "+operation)




users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}

users.update({"matter": 'mean',"titi": "word","teasdf": 90, 'aga': 9032})
users.update({90: [90,33290]})

# print(type(users[90]) == list)



# print(list(range(0,10,2)))

# print(list(range(10,100,30)))
 
# print(sum(list(range(10))), list(range(10)))

# diction = {"test": 1, "b": 3, "daos": 90,"again": 100}

# print(diction)

# match diction:
#     case "test": 
#         print("Testing")
#     case "b" | "again": 
#         print("100 down here")

#     case "daos": 
#         print("going dao")
#     case _: 
#         print("Try me")




def fibonacci(n):
    """

    """
    a,b = 0,1
    while a < n:
        print(a)
        a,b=b, a+b
    



def ask_again(prompt, retries = 4, reminder="Please try again"):
    while True:
        response = input(prompt)
        if response in {'yes', 'y','yep'}:
            return True
        if response in {'no','n','nope','naa'}:
            return False
        retries -= 1
        if retries <0:
            raise ValueError
        print(reminder)


slam = 10
def test(arg=slam):
    print(arg)

# slam = 20
# test()
# test(slam)


