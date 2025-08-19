def longer(filename, width):
    f = open(filename).readlines()
    
    
    for i in f:
        sum = ""
        for elt in i:
            if (i.index(elt) == width):
                sum = f"{sum}\n"
                continue
            sum = sum + elt
        print(f"{sum}\n")
        
    
print(longer("exple1.txt",14))