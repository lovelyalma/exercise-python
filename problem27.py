def cumulative_sum():
    my_list = [1, 2, 3, 4]
    
    for elt in my_list:
        position_elt = my_list.index(elt)
        next_position = position_elt + 1
        if next_position != len(my_list):
          my_list[next_position] = my_list[next_position] + my_list[position_elt]
          
    print(my_list)  
                  
print(cumulative_sum())    