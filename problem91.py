def json_encode(data):
    if isinstance(data, bool):
        return "true" if data else "false"
    elif isinstance(data, (int, float)):
        return str(data)
    elif isinstance(data, str):
        return f'"{data}"'
    elif isinstance(data, list):
        return "[" + ",".join(json_encode(x) for x in data) + "]"
    elif isinstance(data, dict):
        items = [f'{json_encode(k)}:{json_encode(v)}' for k, v in data.items()]
        return "{" + ",".join(items) + "}"
    else:
        raise TypeError(f"Type {type(data)} not supported")


print(json_encode({'a':1,'b':[True, False]}))

