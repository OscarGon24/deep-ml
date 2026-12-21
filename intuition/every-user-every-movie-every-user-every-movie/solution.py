def all_scores(movies, tastes):
    puntajes = []

    for movie in range(len(movies)):
        puntaje = []
        for persona in range(tastes.shape[1]):
            total = 0
            for m, t in zip(movies[movie], tastes[:, persona]):
                total += m * t
            puntaje.append(total)
        puntajes.append(puntaje)

    return puntajes
