'''
Create a class MathUtils with:

A @staticmethod called add(a, b) that returns a + b.
A @classmethod called description(cls) that prints "This is a utility class for math operations."
'''

class MathUtils:
    def __init__(self):
        pass
    #Static method: performs addition without needing class/object
    @staticmethod
    def add(a,b):
        return (a+b)
    #Class method: describes the class itself
    @classmethod
    def description(cls):
        print("This is a utility class for math operations.")

a= MathUtils
print(a.add(3,5)) #Call static method directly
a.description()  #Call class method directly
