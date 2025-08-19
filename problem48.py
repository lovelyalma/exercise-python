def array(m, n):
    return [[None for _ in range(n)] for _ in range(m)]


a = array(2, 3)
print(a) 
a[0][0] = 5
print(a)  
