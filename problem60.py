import time
import os

def file_info(path):
    result = []
    for f in os.listdir(path):
        fullpath = os.path.join(path, f)
        if os.path.isfile(fullpath):
            stat = os.stat(fullpath)
            size = stat.st_size
            mtime = time.ctime(stat.st_mtime)
            result.append((f, size, mtime))
    print(result)


for name, size, mtime in file_info("."):
    print(f"{name}\t{size}\t{mtime}")
