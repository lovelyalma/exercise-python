def print_lines():
    f = open("she.txt").read().split("\n")
    
    new_file = []
    f.sort()
    aleatoire = f[2]
    f[2] = f[3]
    f[3] = aleatoire
    for elt in f:
        print(f"{elt}\n")
    
       
    
print(print_lines())