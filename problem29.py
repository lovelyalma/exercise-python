def unique():
    my_list = [1, 2, 1, 3, 2, 5]
    final_list = []
    
    for elt in my_list:
        if elt in final_list :
            continue
        final_list.append(elt)
    print(final_list)
        
print(unique())