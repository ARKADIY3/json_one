import requests
import json
def user_loads():
    disc_response = json.loads(requests.get("https://jsonplaceholder.typicode.com/users").text)
    for user in disc_response:
        print(f'{user['name']} живет в {user["address"]['city']}')
    print("-"*40)
