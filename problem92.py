import os

def print_tree(path, prefix=""):
    print(prefix + os.path.basename(path) + "/")
    if os.path.isdir(path):
        items = os.listdir(path)
        for i, item in enumerate(items):
            new_prefix = prefix + ("|--" if i < len(items)-1 else "`--")
            print_tree(os.path.join(path, item), prefix=new_prefix)

