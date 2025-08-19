def triplets(n):
    result = []
    for a in range(1, n+1):
        for b in range(1, n+1):
            c = a + b
            if c <= n:
                result.append((a, b, c))
    return result

print(triplets(5))
