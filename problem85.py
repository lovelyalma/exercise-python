def izip(*iterables):
    iterators = [iter(it) for it in iterables]
    while True:
        try:
            yield tuple(next(it) for it in iterators)
        except StopIteration:
            return


for x, y in izip(["a", "b", "c"], [1, 2, 3]):
    print(x, y)
