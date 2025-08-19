def square(x):
    print(x * x)

def mon_map(fonction, iterable):
    return [fonction(element) for element in iterable]


resultat = mon_map(square, range(5))

print(resultat)

