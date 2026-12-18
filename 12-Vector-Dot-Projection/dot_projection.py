def dot_product(v1,v2):
    z=0
    if len(v1)==len(v2):
        for a,b in zip(v1,v2):
            z+=a*b
        return z
    else:
        print('Error: Vector must be the same length')
        return None

def are_orthogonal(v1,v2):
    if len(v1)==len(v2):
        c=dot_product(v1,v2)
        if abs(c)< 1e-9:
         return True
        else:
            return False
    else:
        print('Error: Vector must be the same length')
        return None

def project_vector(v,u):
    if len(v)==len(u):
        numerator = dot_product(v,u)
        denominator= dot_product(u,u)
        scalar=numerator / denominator
        z=[scalar * x for x in u  ]
        return z

    else:
        print('Error: Vector must be the same length')
        return None

 
print(dot_product([1, 2], [3, 4]))
print(are_orthogonal([1, 0], [0, 1]))
print(project_vector([2, 3], [1, 0]))
