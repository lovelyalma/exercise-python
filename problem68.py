
import sys
import zipfile

def main():
    if len(sys.argv) < 3:
        print("Usage: python zip.py <zipfile> <file1> <file2> ...")
        sys.exit(1)

    zip_filename = sys.argv[1]
    files = sys.argv[2:]

    with zipfile.ZipFile(zip_filename, 'w') as zf:
        for f in files:
            zf.write(f)
            print(f"Added {f} to {zip_filename}")

if __name__ == "__main__":
    main()
