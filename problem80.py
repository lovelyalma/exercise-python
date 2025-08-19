import os

def count_lines(dirname):
    total = 0
    for root, dirs, files in os.walk(dirname):
        for f in files:
            if f.endswith(".py"):
                with open(os.path.join(root, f), encoding="utf-8") as file:
                    total += sum(1 for _ in file)
    return total


print("Total lines:", count_lines("."))
