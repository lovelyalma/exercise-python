def vectorize(f):
    def g(lst):
        return [f(x) for x in lst]
    return g


square = lambda x: x*x
f = vectorize(square)
print(f([1,2,3]))  

g = vectorize(len)
print(g(["hello","world"]))  
