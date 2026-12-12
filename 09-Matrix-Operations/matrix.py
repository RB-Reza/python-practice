class Matrix:
    def __init__(self,data):
        self.data = data
    
    def multiply(self,other_matrix):
        c=[ [0, 0] , [0, 0] ]
        
        for x in range( 2 ):
            for y in range( 2 ):
                z=((self.data[x][0] * other_matrix.data[0][y]) + (self.data[x][1] * other_matrix.data[1][y]))
                c[x][y] = z
        return Matrix(c)

    def is_identity(self):
        
        if self.data[0][0] == 1 and self.data[0][1] == 0 and self.data[1][0] == 0 and self.data[1][1] == 1:
            return True
        else:
            return False

    def __str__(self):
        return f'your matrix => {self.data}'

m1=Matrix( [[1, 2] , [3, 4]] )
m2=Matrix( [[5, 6] , [7, 8]] )
print(m1)
print(m2)
print('Is m1 an identity matrix? ')
print(m1.is_identity()) 
print('Multiplication result: ')
print(m1.multiply(m2))
