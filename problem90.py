def tree_reverse(data):
    if isinstance(data, list):
        return [tree_reverse(x) for x in reversed(data)]
    else:
        return data


print(tree_reverse([[1,2],[3,[4,5]],6]))
