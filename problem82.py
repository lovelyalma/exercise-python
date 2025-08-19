import sys

def split_file(n, filename):
    with open(filename, encoding="utf-8") as f:
        lines = f.readlines()

    part = 1
    for i in range(0, len(lines), n):
        outname = f"{filename}.part{part}"
        with open(outname, "w", encoding="utf-8") as out:
            out.writelines(lines[i:i+n])
        print(f"Created {outname}")
        part += 1

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python split.py <n> <filename>")
        sys.exit(1)

    n = int(sys.argv[1])
    filename = sys.argv[2]
    split_file(n, filename)
