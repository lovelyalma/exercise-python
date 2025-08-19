def my_filter(f, a):
  
    return [item for item in a if f(item)]

def even(x):
    return x % 2 == 0

print(my_filter(even, range(10)))