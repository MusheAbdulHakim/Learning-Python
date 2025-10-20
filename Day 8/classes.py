class A:
    
    def testingA():
        print("Testing As")



class Dog:
    name = 'No Name'
    def __init__(self, name):
        self.name = name


# dog1 = Dog('Good boy')

# dog2 = Dog
# print(dog2.name)

class Array:
    """A simple array class"""
    data = []
    def __init__(self):
        self.data

    def all(self):
        """Get all the items in the array"""
        return self.data

    def get(self, index):
        return self.data[index]

    def add(self, item):
        self.data.append(item)
        return self.data

    def remove(self, index):
        del self.data[index]
        return self.data

    def edit(self, index, item):
        self.data[index] = item
        return self.data

    
 


arr = Array()

(arr.add('first'))
(arr.add('rdhid'))
(arr.add('second'))
# print(arr.all())
# print(arr.remove(0))
# print(arr.edit(0,'editted'))
# print(arr.get(-1))
# print(arr.__doc__)
# print(arr.all().__doc__)
print(type(arr.all))


def testingDoc():
    """This is a test of the docstring"""
    return 'Hello world'


# print(testingDoc())


if(True):
    class newClass:
        def getname():
            username = "Mushe Abdul-Hakim"
            return username



# print(newClass.getname())