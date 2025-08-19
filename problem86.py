def product(a, b):
    if b == 0:
        return 0
    elif b > 0:
        return a + product(a, b - 1)
    else: 
        return -product(a, -b)

print(product(4, 3))  
print(product(4, -3))
