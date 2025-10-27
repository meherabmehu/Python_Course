'''
Create a class Employee with a private attribute _salary.

Use @property to define a getter for salary.
Use @salary.setter to prevent setting negative values (print a warning instead).
Create an object and test by setting positive and negative salaries.
'''

class Employee:
    def __init__(self, salary):
        self._salary = salary   # Private attribute

    @property
    def salary(self):
        """Getter for salary"""
        return self._salary

    @salary.setter
    def salary(self, value):
        """Setter for salary — prevents negative values"""
        if value < 0:
            print("⚠️ Hey, please don't provide a negative salary!")
        else:
            self._salary = value


# --- Testing the class ---

# Create an object with initial salary 3000
e = Employee(3000)

# Try to set a negative salary
e.salary = -5000    # Should show warning
print("Current Salary:", e.salary)   # Should still be 3000

# Try to set a positive salary
e.salary = 7000
print("Updated Salary:", e.salary)   # Should now be 7000

