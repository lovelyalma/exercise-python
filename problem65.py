
import sys
import urllib.request
import re

def extract_links(url):
    response = urllib.request.urlopen(url)
    html = response.read().decode("utf-8")
    links = re.findall(r'href=["\'](.*?)["\']', html)
    for link in links:
        print(link)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python links.py <url>")
    else:
        extract_links(sys.argv[1])
