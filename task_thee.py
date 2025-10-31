def task_thee():
    string = "name=Артур;age=18;group=ИС-4;grade_exam=4.5"

    items = string.split(';')
    result = [item.split('=') for item in items]

    result_dict = {key: value for key, value in result}

    print("Словарь:", result_dict)





task_thee()