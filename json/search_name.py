
def search_name():
    search_names = input('Введите желаемый запрос: ')
    for user in json_data:
        if search_names.lower() == user["name"].lower():
            print(f'ID: {user["id"]} | '
                  f'Name: {user["name"]} | '
                  f'Username: {user["username"]} | '
                  f'Email: {user["email"]} | '
                  f'Website: {user["website"]}')
search_name()