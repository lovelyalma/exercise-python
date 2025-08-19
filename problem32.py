def lensort():
    my_list = ['python' ,'perl' ,'java' ,'c' ,'haskell' ,'ruby' ]
    
    my_list.sort(key = len)
    print(my_list)
    
print(lensort())