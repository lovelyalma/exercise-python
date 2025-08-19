def center_align():
    f = open("she.txt").readlines()
    
    
    for elt in f:
        long = int(len(elt) / 2)
        elt = (" " * long) + elt
        print(elt)
print(center_align())