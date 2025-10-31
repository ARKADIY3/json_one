def task_one():
    text = input("Введите текст: ")
    sum_len = sum(len(texts) for texts in text)
    print()
    print(f"Всего слов в строке - {len(text.split())}")
    print(f"Всего символов в строке - {sum_len}")
    print()

    len_str = max(text.split() , key=len)
    len_symbol = len(len_str)
    print(f"Самое длиное слово - '{len_str}' в нем содержится - {len_symbol} символов")
    print(f"Всего уникальных слов в строке - {len(text.split())}")
    my_text =sorted(set(text.split()))
    for texts in my_text:
        print(f"Слово - {texts}")
