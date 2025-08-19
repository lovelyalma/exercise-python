def slizing():
    
    my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    divider = 3
    final_list = []
    i = 0
    while i < len(my_list) :
        counter = my_list[i :  i + divider]
        final_list.append(counter)
        i = counter[-1]
        
    print(final_list)
    
    
print(slizing())    
            
  
                        
            
            
            
            
            
            
            
            
            
            
            
            
            