class employee:
    def __init__(self, salary, name, bond):
        self.salary=salary #create an instance attribute of name salary and assign it with salary
        self.name=name #create an instance attribute of name "name" and assign it with name
        self.bond=bond #create an instance attribute of name bond and assign it with bond

    def get_salary(self):
        return self.salary, self.name, self.bond
    
    def get_info(self):
        print(f"The name of the employee is {self.name}. Salary is {self.salary}. The bond is for {self.bond}")

# create object (arguments must match parameter order)
e = employee("Meherab Mehu", 40000, 4)

# Access methods properly
#print(e.get_salary())    # prints salary
e.get_info()             # prints employee info


    
         