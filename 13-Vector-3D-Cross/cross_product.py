import math as ma

def cross_product_3D(v1,v2):
    if len(v1) == 3 and len(v2) == 3:
    
        z = [0, 0, 0]
        z[0] = v1[1] * v2[2] - v1[2] * v2[1]
        z[1] = v1[2] * v2[0] - v1[0] * v2[2]
        z[2] = v1[0] * v2[1] - v1[1] * v2[0]
        
        return z   
    else:
        print ('Error: 3D vector must have exactly 3 elements')
        return None

def parallelogram_area_3D(v1,v2):
    s=cross_product_3D(v1,v2)
    
    if s is None:
        return None
    s1=ma.sqrt(s[0]**2 + s[1]**2 + s[2]**2)
    return s1 

if __name__ == '__main__':
    a = [1, 2, 3] 
    b = [4, 5, 6] 

    print('Cross product: ',cross_product_3D(a, b))
    print('parallelogram area: ',parallelogram_area_3D(a, b))
    print('Collinear test:',cross_product_3D([1, 2, 3], [2, 4, 6]))
    print('Invalid length test:',cross_product_3D([1, 2], [4, 5, 6]))
