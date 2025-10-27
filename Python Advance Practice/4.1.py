'''
Create a class Book with attributes title and author.

Implement __str__() so that printing the object displays "Title by Author".
Implement __len__() so that len(book) returns the length of the title.
'''

class Book:
    def __init__(self, title, author):
        self.title= title
        self.author= author

    def __str__(self):
        return (f"{self.title} by {self.author}")
    
    def __len__(self):
        return len(self.title)
    
b=Book("Python Course","Harry")
print(b)
print(len(b))

#Create two Book objects and test these methods.
b1=Book("Java Course","John Doe")
print(b1)
print(len(b1))