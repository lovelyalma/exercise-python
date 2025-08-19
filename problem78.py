import os

def findfiles(dirname):
    for root, dirs, files in os.walk(dirname):
        for f in files:
            yield os.path.join(root, f)


for path in findfiles("."):
    print(path)
