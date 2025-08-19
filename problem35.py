def extsort():
    # a = 1234
    # b = "world"
    # print("%s %s"%(a, b))
    # print('Chapter %d: %s'%(2,'DataStructures'))
    
    my_list = ['a.c','a.py','b.py','bar.txt','foo.txt','x.c']
    for elt in my_list:
        x = elt.split(".")
        my_list.sort(key= lambda x:x[1])
    print(my_list)
    
        
    
 
print(extsort())