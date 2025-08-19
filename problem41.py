def longer(filename, width):
    f = open(filename).readlines()
    
    
    for i in f:
        sum = ""
        for elt in i:
            if (i.index(elt) == width) and elt == " ":
                sum = f"{sum}\n"
            sum = sum + elt
        print(f"{sum}\n")
        
    
print(longer("exple1.txt",6))