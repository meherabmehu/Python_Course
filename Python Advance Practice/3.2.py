#Call both methods without creating an object.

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

print(MathUtils.add(3,5)) #Call static method without creating object
MathUtils.description()  #Call class method without creating object