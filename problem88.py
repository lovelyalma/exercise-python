def unflatten_dict(d, sep='.'):
    result = {}
    for k, v in d.items():
        keys = k.split(sep)
        d_ref = result
        for key in keys[:-1]:
            if key not in d_ref:
                d_ref[key] = {}
            d_ref = d_ref[key]
        d_ref[keys[-1]] = v
    return result


print(unflatten_dict({'a':1,'b.x':2,'b.y':3,'c':4}))

