import time

def profile(f):
    def g(*args, **kwargs):
        start = time.time()
        result = f(*args, **kwargs)
        end = time.time()
        print(f"Time taken: {end-start:.6f} sec")
        return result
    return g


@profile
def fib(n):
    if n <= 1:
        return 1
    return fib(n-1) + fib(n-2)


