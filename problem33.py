def unique():
    my_list: str = ['python' ,'Java' ,'java' ,'Python' ]
    final_list = []
    
    my_list.sort()
    for elt in my_list:
        if elt == elt.lower():
            final_list.append(elt)
    print(final_list)
    
print(unique())