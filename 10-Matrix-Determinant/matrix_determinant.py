class Matrix:
    def __init__(self,matrix1):
        self.matrix1=matrix1

    def multiply(self,other_matrix):
        c=[[0,0],[0,0]]
        for x in range(2):
            for y in range(2):
                z=((self.matrix1[x][0]*other_matrix.matrix1[0][y])+(self.matrix1[x][1]*other_matrix.matrix1[1][y]))
                c[x][y]=z
        return Matrix(c)

    def is_identity(self):
        if self.matrix1[0][0]==1 and self.matrix1[0][1]==0 and self.matrix1[1][0]==0 and self.matrix1[1][1]==1:
            return True
        else:
            return False
    def determinant(self):
        if len(self.matrix1)==2:
            return (self.matrix1[0][0]*self.matrix1[1][1])-(self.matrix1[0][1]*self.matrix1[1][0])
        elif len(self.matrix1)==3:
            return ((self.matrix1[0][0]*self.matrix1[1][1]*self.matrix1[2][2])+
                    (self.matrix1[0][1]*self.matrix1[1][2]*self.matrix1[2][0])+
                    (self.matrix1[0][2]*self.matrix1[1][0]*self.matrix1[2][1]))-((self.matrix1[0][2]*self.matrix1[1][1]*self.matrix1[2][0])+
                                                                                 (self.matrix1[0][0]*self.matrix1[1][2]*self.matrix1[2][1])+
                                                                                 (self.matrix1[0][1]*self.matrix1[1][0]*self.matrix1[2][2]))
        else:
            print('please enter a 2x2 or 3x3 matrix ') 
            return None
    def is_invertible(self):
        if self.determinant()!=0 :
            return True
        else:
            return False
    def is_singular(self):
            if self.determinant()==0 :
                return True
            else:
                return False
        
    def __str__(self):
        return f'your matrix => {self.matrix1}'

m1=Matrix([[1,2],[3,4]])
m2=Matrix([[5,6],[7,8]])
m3=Matrix([[1,2,3],[4,5,6],[7,8,9]])
print(m1.multiply(m2)) 
print(m1.is_invertible()) 
print('Determinant of m3: ',m3.determinant())
