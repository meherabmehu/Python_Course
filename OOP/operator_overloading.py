class point:
    def __init__(self,x,y):
        self.x=x
        self.y= y

    def sum(self, p):
        return point((self.x+p.x),(self.y+p.y))
    
    def print_point(self):
        print(f"X is {self.x} and Y is {self.y}")

    def __add__(self,p):
        return point((self.x+p.x),(self.y+p.y))
    
p1 = point(3,2)
p2 = point(6,5)

p_sum = p1.sum(p2)#Returns a New point which sum of p1 and p2
p_add = p1 + p2  # we overload the + operator by writing __add__ function

p_sum.print_point() 
p_add.print_point()


'''
Other useful magic methods: (You don't need to memorize them all, but be aware they exist!)

__sub__ (-), __mul__ (*), __truediv__ (/), __eq__ (==), __ne__ (!=), __lt__ (<), __gt__ (>), __len__ (len()), __getitem__, __setitem__, __delitem__ (for list/dictionary-like behavior – allowing you to use [] with your objects).
'''

