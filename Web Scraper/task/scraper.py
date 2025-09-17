import requests
from bs4 import BeautifulSoup

url = input()
headers = {'Accept-Language': 'en-US,en;q=0.5'}

try:
    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.content, 'html.parser')

    title_element = soup.find('title')
    meta_description = soup.find('meta', attrs={'name': 'description'})

    if title_element and meta_description:
        r_dict = {'title': title_element.get_text(), 'description': meta_description.get('content')}
        print(r_dict)
    else:
        print("Invalid page!")

except Exception as e:
    print("Invalid page!")

