import math as m

class Vector:
    def __init__(self, components):
        self.components = components

    def add(self, other):
        result0 = []
        
        for x in range(len(self.components)):
            c = other.components[x]+self.components[x]
            result0.append(c)
        return Vector(result0)
    
    def magnitude(self):
        sum_squares = 0
        
        for items in self.components:
            sum_squares += items**2
        resuel1 = m.sqrt(sum_squares)
        return resuel1
    
    def scale(self, k):
        result2 = []
        vale = 0
       
        for x in self.components:
            vale = k*x
            result2.append(vale)
        return Vector(result2)
    
    def __str__(self):
        return ( f' vector => {self.components}') 
