class Matrix: 
    
    def __init__(self,matrix1):
        self.matrix1=matrix1

    def multiply(self,other_matrix):
        c=[[0 for _ in range(len(other_matrix.matrix1[0]))] for _ in range(len(self.matrix1))]
        if len(self.matrix1[0])==len(other_matrix.matrix1):
            for x in range(len(self.matrix1)):
                for y in range(len(other_matrix.matrix1[0])):
                    z=0
                    for k in range(len(self.matrix1[0])):
                        z=z+(self.matrix1[x][k]*other_matrix.matrix1[k][y])
                    c[x][y]=z
            return Matrix(c)
        else:
            print('Error: matrix dimensions do not match')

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
            print('please enter a 2x2 or 3x3 matrix') 
    
    def is_invertible(self):
        
        if self.determinant()!=0 :
            return True
        
        else:
            return False
    
    def is_singular(self):
           
        if self.determinant()==0:
            return True

        else:
            return False
    
    def power(self,n):
        
        if n==0:
            size=len(self.matrix1)
            if size==len(self.matrix1[0]):
                identity_list=[[1 if [i]==[j] else 0 for i in range(size)] for j in range(size)]
                return Matrix(identity_list)
            else:
                return False
        elif n==1:
            return Matrix(self.matrix1)
        
        elif n>1:
            result=self
            for _ in range(n-1):
               result=result.multiply(self)
            return result
        else:
            return False
    
    def transpose(self):
        new_matrix=[[] for _ in range(len(self.matrix1[0]))]
        
        for i in range(len(self.matrix1)):
            for j in range(len(self.matrix1[0])):
                new_matrix[j].append(self.matrix1[i][j])
        
        return Matrix(new_matrix)

    def is_symmetric(self): 
        
        if self.matrix1==self.transpose().matrix1:
            return True
        else:
            return False

    def is_orthogonal(self):
        size=len(self.matrix1)
        
        if size==len(self.matrix1[0]):
            identity_list=[[1 if i==j else 0 for i in range(size)] for j in range(size)]
        else:
            return False
        matrix2=self.multiply(self.transpose())
        for i in range(len(matrix2.matrix1)):
            for j in range(len(matrix2.matrix1[0])):
                if not(abs(matrix2.matrix1[i][j]-identity_list[i][j])< 1e-9):
                    return False
        return True
    
    def classify_transformation(self):
        size=len(self.matrix1)
        det=self.determinant()
        if 1<size<4 and 1<len(self.matrix1[0])<4:
            if abs(det) < 1e-9 :
                return('singular')
            elif self.is_orthogonal()==True and abs(det-1) < 1e-9 :
                return('rotation')
            elif self.is_orthogonal()==True and  abs(det+1) < 1e-9 :
                return('reflection')
            else:
                return('general')
        else:
            return ('please provide a 2x2 or 3x3 matrix')

    def __str__(self):
        return f'Your matrix => {self.matrix1}'

import math as ma

m1=Matrix([[ma.sqrt(2)/2,-ma.sqrt(2)/2],[ma.sqrt(2)/2,ma.sqrt(2)/2]])
m2=Matrix([[5,6],[7,8]])
m3=Matrix([[1,2,3],[4,5,6],[7,8,9]])
m4=Matrix([[1,0],[0,-1]])
print(m1.classify_transformation()) 
print(m3.classify_transformation()) 
print(m4.classify_transformation()) 
print(m1.is_invertible()) 


