def unique():
    my_list: set = ['python' ,'Java' ,'java' ,'Python' ]
    final_list = []
    
    my_list.sort()
    for elt in my_list:
        if elt == elt.lower() in my_list:
            final_list.append(elt)
    print(final_list)
    
print(unique())