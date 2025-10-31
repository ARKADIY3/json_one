from user_loads import user_loads
from search_name import search_name
from search_cities import search_cities

import requests
import json

response = requests.get("https://jsonplaceholder.typicode.com/users")

with open('../users.json', 'w', encoding='utf-8') as f:
    json.dump(response.json(), f, indent=4)

with open('../users.json', 'r', encoding='utf-8') as f:
    json_data = json.load(f)


if response.status_code == 200:
    print('-' * 40)
    print('Запрос вернул статус 200')
    print('-' * 40)
else:
    print(response.status_code)


while True:
    if response.status_code == 200:
        user_loads()
        print('-' * 40)
        search_name()
        print('-' * 40)
        search_cities()
        print('-' * 40)

