def invertdict(d):
    return {v: k for k, v in d.items()}


print(invertdict({'x':1,'y':2,'z':3}))

