import sys
import re

def strip_html(filename):
    with open(filename, encoding="utf-8") as f:
        content = f.read()
    text = re.sub(r"<.*?>", "", content)
    print(text)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python antihtml.py <html_file>")
    else:
        strip_html(sys.argv[1])
