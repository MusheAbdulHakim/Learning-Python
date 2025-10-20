
def test_global():
    global statement 
    statement = 'This is my statement'


test_global()
print("Testing global: ", statement)

# statementx = "statement x here"
# test_nonelocal()
# print("none local: ",statementx)


def test_scopes():
    statementx = "Initial statement"
    def test_nonelocal():
        nonlocal statementx 
        statementx = 'testing'
    def testing():
        print('testing')

    def another():
        print("Another one")

    testing()
    another()


test_scopes()