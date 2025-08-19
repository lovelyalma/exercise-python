def my_enumerate(iterable, start=0):
    index = start
    for value in iterable:
        yield index, value
        index += 1


for i, c in my_enumerate(["a", "b", "c"]):
    print(i, c)
