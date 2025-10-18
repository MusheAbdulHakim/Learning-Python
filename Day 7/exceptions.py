import sys

class B (Exception):
    pass

class C (B):
    pass

class D(C):
    pass


# for item in [D,B,C]:
#     try:
#         raise item()
    
#     except C:
#         print('C')
#     except B:
#         print('B')
#     except D:
#         print('D')


# try:
#     with open('test.txt') as file:
#         line = file.readline()
#         print(line.strip(), int(line.strip()))
# except ValueError as err: 
#     print(f"Value error: {err=}")
# except OSError as err: 
#     print(f"OS error: {err}, {type(err)=}")
# except Exception as err:
#     print(f"Exception {err}, {type(err)=}")
#     raise err
# else:
#     print('going for the else statement')


# for arg in sys.argv[:]:
#     try:
#         f = open(arg)
#     except OSError as e:
#         print("cannot open the file")
#     except Exception as e:
#         print(f"Exception {e}")
#     else:
#         print(arg, "has length of ", len(f.readlines()))
#         f.close()
#     finally: 
#         print("going final")

# try:
#     with open("wild") as file:
#         file.readline()

# except OSError as e:
#     print("We couldn't open the file", e)
#     raise RuntimeError("An exception during opening") from e
    # raise RuntimeError("An exception during opening") from exec

# try:
#     with open('wild') as file:
#         file.read()
# except TypeError as e:
#     print('type error')
# finally: ## This will execute before the OSException is raised
#     print('going finals')


def testFinal():
    try:
        with open('wild') as file:
            file.read()
    except TypeError as e:
        print('type error')
    finally: ## return statement will prevent the OSException from being raised
        # print('going finals')
        return "returning string"
    


def exceptGroup():
    raise ExceptionGroup('grouping',[
        OSError(1),
        TypeError(2),
        SystemError(3),
        ExceptionGroup(
            "group2",
            [
                OSError(4),
                RecursionError(5)
            ]
        )  
    ])


# try:
#     exceptGroup()
# except* TypeError as er:
    # print("Type error occuring", er)
# except OSError as er: ## without * exception won't be caught
    ## er.add_note("to add note to the exception")
#     print("os erro", er)

