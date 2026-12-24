import math as ma

def unit_vectors(vectors):
    
    result = []
    for items in range(len(vectors)):
        x = sum(val ** 2 for val in vectors[items])
        t = ma.sqrt( x )
        if  ma.isclose(1, t):
            result.append(vectors[items])
    
    return result

def rotation_matrix_2D(theta):
    
    z = [[ma.cos(theta), -ma.sin(theta)], [ ma.sin(theta) , ma.cos(theta)]]
    
    return z

def rotate_vector_2D(v,matrix):
    
    x_new = (matrix[0][0] * v[0]) + (matrix[0][1] * v[1])
    y_new = (matrix[1][0] * v[0]) + (matrix[1][1] * v[1])
    z = (x_new,y_new)
    
    return z

if __name__ == '__main__':
    
    print(unit_vectors([[3, 4], [1, 0], [0, 1]]))
    print(unit_vectors([[0, 1], [5, 12]]))
    print(rotation_matrix_2D(ma.pi / 2))
    matrix = rotation_matrix_2D(ma.pi / 2)
    print(rotate_vector_2D([1, 0], matrix))
