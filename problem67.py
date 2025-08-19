
import urllib.request
import json

def get_my_ip():
    url = "http://httpbin.org/get"
    response = urllib.request.urlopen(url)
    data = json.load(response)
    print(data["origin"])   # juste l’IP

if __name__ == "__main__":
    get_my_ip()
