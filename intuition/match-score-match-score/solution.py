def match(taste, movie):
    total = 0
    for t, m in zip(taste, movie):
        total += t * m
    return total

