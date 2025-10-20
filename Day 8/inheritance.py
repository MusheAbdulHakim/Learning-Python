class CustomException(Exception):
    def __init__(self):
        self.exception = Exception
    def getMessage(self):
        self.exception.__cause__




class Programming:
    type = None
    def __init__(self):
        self.type
    def getType(self):
        return self.type


class Python:
    def isMultiple(self):
        return True


class CPython(Programming, Python):
    def isMultiple(self):
        return True





from dataclasses import dataclass

@dataclass
class Employee:
    name: str
    age: int
    salary: float
    is_registered: bool
    emergency_contacts: {}



# print(Employee('Mushe Code',20,20903.90, True, {'name': 'wife', 'phone': '233542441933'}))




# testExcep = CustomException()

# print(isinstance(testExcep, Exception))
# print(issubclass(testExcep))

print(CPython().isMultiple())