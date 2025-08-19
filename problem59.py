import os
from collections import Counter

def extcount(path):
    exts = []
    for f in os.listdir(path):
        if os.path.isfile(os.path.join(path, f)):
            ext = os.path.splitext(f)[1][1:]  
            exts.append(ext if ext else "noext")
    return Counter(exts)

print(extcount("src"))
{'py': 14, 'txt': 4, 'csv': 1}
