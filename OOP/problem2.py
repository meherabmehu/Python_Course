'''
2. Constructor and Attributes
Create a class Person with a constructor (__init__) that accepts name and age as arguments and stores them as instance attributes.
Create an object and print the person’s name and age.
'''



class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Create an object of Person
person1 = Person("Meherab Hossain", 21)

# Print person's name and age
print("Name:", person1.name)
print("Age:", person1.age)



'''class Person:
    def __init__(self, name, age):
        self.name = name 
        self.age = age

p1 = Person("John Doe", 45)
print(p1.name, p1.age)'''