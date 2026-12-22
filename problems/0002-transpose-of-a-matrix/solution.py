import numpy as np
def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:

    matriz = []

    for linea in range(len(a[0])):
        p = [fila[linea] for fila in a]
        matriz.append(p)
    
    return matriz