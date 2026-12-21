def distance(a, b):
    suma = 0
    for x, y in zip(a, b):
        suma += (y - x) ** 2
    return suma ** 0.5
