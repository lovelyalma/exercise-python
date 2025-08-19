def grep(filename, word_found):
    f = open(filename).read().split("\n")
    final_list = []
    
    for elt in f:
        if word_found in elt:
            final_list.append(elt)
        continue
    for i in final_list:
        print(f"{i}\n")
    
print(grep("exple1.txt","to"))