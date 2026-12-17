import numpy as np

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    np_a = np.array(a)
    np_b = np.array(b)

    if len(np_a[1]) != len(np_b[0]):
        return -1
    
    c = np_a @ np_b    
    return c