class employee:
    company= "asus" #this is class attribute



    def __init__(self, salary, name, bond, company):
        self.salary=salary #create an instance attribute of name salary and assign it with salary
        self.name=name #create an instance attribute of name "name" and assign it with name
        self.bond=bond #create an instance attribute of name bond and assign it with bond
        self.company= company #create an instance attribute of name company and assign it with company

    def get_salary(self):
        return self.salary, self.name, self.bond
    
    def get_info(self):
        print(f"The name of the employee is {self.name}. Salary is {self.salary}. The bond is for {self.bond}")

e= employee(40000, "Meherab Mehu", 4, "Lenevo")
print(e.company) #will always print instance attribute whenever present
print(employee.company) #this will always print the class attribute


#object introspection
print(dir(e))