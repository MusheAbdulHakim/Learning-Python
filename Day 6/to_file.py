import os

# with open("first_file.txt","r+", encoding="UTF-8") as file:
#     file.write("Hello world!!")

# with open('first_file.txt') as file:
#     print(file.readline())




# file = open('first_file.txt')
# print(file.readlines())
# file.close()
# print(file.readlines())

# with open("first_file.txt","r+") as file:
#     file.write('Testing the file write again\n')
#     file.write("Adding another line")


## modify some line in a file 

# file = open("first_file.txt", "r+")
# lines = file.readlines()
# del lines[-1]
# lines.append("Last Modifier")
# file.writelines(lines)
# print(lines)
# file.close()

## Write to json
# import json

# file_content = None
# with open("first_file.txt", "r") as file:
#     file_content = json.dumps(file.readlines())


# print(file_content)


## Errors
# while True print("Hello world")

#ZeroDivisionError
# print(10/0)