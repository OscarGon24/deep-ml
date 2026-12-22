import numpy as np

def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    result = []
    for m1 in range(len(a)):
        if len(a[1]) != len(b):
            result = -1
        else:
            result.append(np.dot(a[m1], b)) 

    return result