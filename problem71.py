from bs4 import BeautifulSoup
import requests

url = "http://example.com"
html = requests.get(url).text

soup = BeautifulSoup(html, "html.parser")

for link in soup.find_all("a"):
    print(link.get("href"))
