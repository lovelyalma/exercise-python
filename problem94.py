def permute(lst):
    if not lst:
        return [[]]
    result = []
    for i, x in enumerate(lst):
        for p in permute(lst[:i] + lst[i+1:]):
            result.append([x] + p)
    return result

print(permute([1,2,3]))
