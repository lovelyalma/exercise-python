def dups():
    my_list = [1, 2, 1, 3, 2, 5]
    final_list = []
    
    for elt in my_list:
        occurences = my_list.count(elt)
        if occurences > 1 and elt not in final_list :
            final_list.append(elt)
        continue
    print(final_list)
    
print(dups())