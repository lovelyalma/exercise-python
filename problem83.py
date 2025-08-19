import itertools

def peep(it):
    it1, it2 = itertools.tee(it)  
    first = next(it1)
    return first, itertools.chain([first], it1)


it = iter(range(5))
x, it1 = peep(it)
print(x, list(it1))
