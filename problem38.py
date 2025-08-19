def head(filename):
    f = open(filename).read().split("\n")
    print("----la fonctiion head-----")
    for i in range(5):
        print(f"{f[i]} \n")
        
def tail(filename):
    f = open(filename).read().split("\n")
    print("----la fonctiion tail-----\n")
    print(f"{f[-5:len(f)]} \n")
    
          
print(head("exple1.txt"))
print(tail("exple1.txt"))