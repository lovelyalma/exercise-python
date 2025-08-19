import os

def print_tree(path, indent=""):
    for item in os.listdir(path):
        fullpath = os.path.join(path, item)
        print(indent + "|-- " + item)
        if os.path.isdir(fullpath):
            print_tree(fullpath, indent + "   ")


print_tree(".")
