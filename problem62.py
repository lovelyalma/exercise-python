import sys
import os
import urllib.request

def wget(url):
    if url.endswith('/'):
        filename = "index.html"
    else:
        filename = os.path.basename(url)

    print(f"saving {url} as {filename}.")
    urllib.request.urlretrieve(url, filename)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python wget.py <url>")
    else:
        wget(sys.argv[1])
