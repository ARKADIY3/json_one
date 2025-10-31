def task_two():
    name = input('Введите имя: ')
    age = input('Введите возраст: ')
    list_ratings = input('Введите оценки: ')
    ratings = list_ratings.split()
    status = input('Введите статус: ')


    my_list = [
        {'name': name, 'age': age, 'list_ratings': [int(value) for value in ratings], 'status': status},
    ]
    for item in my_list:
        print(f'Добавлен студент в ручную. Его имя {item['name']} его возраст {item['age']}')
    print('-'*40)

    my_list.extend([
        {'name': 'Аркадий', 'age': '20', 'list_ratings': [3, 4, 5], 'status': 'учется'},
        {'name': 'Петя', 'age': '19', 'list_ratings': [2, 2, 2], 'status': 'отчислен'},
    ])

    for item in my_list:
        result = sum(item['list_ratings'])/len(item['list_ratings'])
        ratings = ' | '.join(str(num) for num in item['list_ratings'])
        print(f"Студент - {item['name']}, "
              f"возрост - {item['age']}, "
              f"оценки - {ratings}, "
              f"статус - {item['status']}, "
              f"средний балл = {result}"
              )
    print('-' * 40)

    max_result = max(my_list ,key= lambda item: sum(item['list_ratings'])/len(item['list_ratings']))
    max_results = sum(max_result['list_ratings'])/len(max_result['list_ratings'])
    print(f'Самый высокий балл у студента {max_result['name']} его средний балл {max_results}')
    print('-' * 40)

    print('Список студентов с среднем баллом >= 4.0:')
    for item in my_list:
        result = sum(item['list_ratings']) / len(item['list_ratings'])
        if result >= 4:
            print(f'{item["name"]} {result}')
    print('-' * 40)

    count = sum(1 for item in my_list if item['status'] == 'отчислен')
    print(f'Количество отчисленных студентов {count}')
    for item in my_list:
        if item['status'] == 'отчислен':
            print(f'{item["name"]} {item['status']}')

task_two()




























