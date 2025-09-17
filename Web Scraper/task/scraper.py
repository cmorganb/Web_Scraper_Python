import requests
from bs4 import BeautifulSoup

url = input()
headers = {'Accept-Language': 'en-US,en;q=0.5', 'Accept': 'application/json'}
response = requests.get(url, headers=headers)
r = response.json()

soup = BeautifulSoup

if r['status'] != 200:
    print("Invalid resource!")
else:
    print(r['joke'])

