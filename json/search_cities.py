from main_json import json_data

def search_cities():
    search_city = input('Введите город для поиска: ')
    for user in json_data:
        if search_city.lower() == user['address']['city'].lower():
            print(f'ID: {user["id"]} | '
                  f'Name: {user['name']} | '
                  f'Username: {user["username"]} | '
                  f'Email: {user["email"]} | '
                  f'Website: {user["website"]}')
search_cities()