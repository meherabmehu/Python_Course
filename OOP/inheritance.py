class Animal:  # Parent class (superclass)
    location= "Bangladesh"
    def __init__(self, name):
        self.name = name
 
    def speak(self):
        print("Speaking Now.....")
 
class Dog(Animal):  # Dog inherits from Animal (Dog is a subclass of Animal) and This is how inheritance done in python
    def speak(self):  # We *override* the speak method (more on this later)
        super().speak()
        print("Woof!")


a= Animal("Dog")
a.speak()
d= Dog("Tommy")
d.speak()
print(d.location)