def treemap(f, data):
    result = []
    for x in data:
        if isinstance(x, list):
            result.append(treemap(f, x))
        else:
            result.append(f(x))
    return result

print(treemap(lambda x: x*x, [1,2,[3,4,[5]]]))

