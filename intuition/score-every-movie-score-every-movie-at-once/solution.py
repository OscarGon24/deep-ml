def scores(movies, taste):
    puntajes = []

    for movie in range(len(movies)):
        total = 0
        for t, m in zip(taste, movies[movie]):
            total += t * m
        
        puntajes.append(total)
    return puntajes