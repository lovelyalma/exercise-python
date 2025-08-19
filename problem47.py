def enumerate_list(lst):
    return [(i, lst[i]) for i in range(len(lst))]


print(enumerate_list(["a", "b", "c"]))

for index, value in enumerate_list(["a","b","c"]):
    print(index, value)
