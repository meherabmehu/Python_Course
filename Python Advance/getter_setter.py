class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def first_name(self):
        l = self.name.split(" ")
        print(l)        # optional, just to see the split result
        return l[0]
    
    def set_first_name(self, first):
        l = self.name.split(" ")
        new_name = f"{first} {l[1]}"
        self.name = new_name

e = Employee("Meherab Mehu", 45999)
print(e.first_name())   # Prints the first name
e.set_first_name("Siam")  # Changes first name to "Siam"
print(e.name)            # Prints the updated name
