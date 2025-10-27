# Implement __add__ in a Vector class so that adding two Vector objects returns a new Vector with summed components.

# Define a Vector class
class Vector:
    def __init__(self, x, y):
        # Initialize vector components
        self.x = x
        self.y = y

    # Define the addition behavior for Vector objects
    def __add__(self, other):
        # Return a new Vector whose components are the sum of the two vectors
        return Vector(self.x + other.x, self.y + other.y)

    # Define how the Vector object is displayed when printed
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

# --- Test the Vector addition ---
v1 = Vector(2, 3)
v2 = Vector(4, 5)

# Add two vectors using the + operator (calls __add__)
v3 = v1 + v2

# Print the result
print(v3)  # Output: Vector(6, 8)

