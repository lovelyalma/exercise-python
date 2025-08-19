def count_py_files(dirname):
    count = 0
    for root, dirs, files in os.walk(dirname):
        for f in files:
            if f.endswith(".py"):
                count += 1
    return count


print("Python files:", count_py_files("."))
