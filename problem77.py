import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python longlines.py <file1> <file2> ...")
        sys.exit(1)

    for filename in sys.argv[1:]:
        with open(filename) as f:
            for line in f:
                if len(line.strip()) > 40:
                    print(f"{filename}: {line.strip()}")

if __name__ == "__main__":
    main()
