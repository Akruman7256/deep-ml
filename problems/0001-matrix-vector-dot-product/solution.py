import numpy as np

def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.

    a = np.array(a)
    b = np.array(b)
    # a is 3x3 and b is 3x1
    if a.shape[1]!=b.shape[0]:
        return -1
    
    dot_p = np.dot(a,b)
    dot_p = dot_p.tolist()

    return dot_p