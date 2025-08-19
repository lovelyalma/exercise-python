def longer(filename, width):
    f = open(filename).readlines()
    sum = ""
    
    for i in f:
        for elt in i:
            if (i.index(elt) == width):
                sum = f"{sum}\n"
            sum = sum + elt
        print(f"{sum}\n")
        
    
print(longer("exple1.txt",14))