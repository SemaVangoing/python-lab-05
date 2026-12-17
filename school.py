def read_class():
    name = input("Обозначение класса: ").strip()
    size_text = input("Число учащихся: ")
    size = int(size_text)
    if not name or size < 0:
        raise ValueError
    return name, size


def main():
    try:
        attempts = int(input("Количество классов: "))
        if attempts < 0:
            raise ValueError
    except ValueError:
        print("Ошибка: количество классов должно быть целым неотрицательным")
        return 1

    school = {}
    for index in range(attempts + 2):
        if index < attempts:
            operation = "Ввод"
        elif index == attempts:
            operation = "Изменение"
        else:
            operation = "Добавление"
        print(operation)
        try:
            name, size = read_class()
        except ValueError:
            print("Ошибка: обозначение пусто или численность неверна")
            continue

        if operation == "Изменение" and name not in school:
            print("Ошибка: изменяемого класса нет")
        elif operation != "Изменение" and name in school:
            print("Ошибка: класс уже существует")
        else:
            school[name] = size

    name = input("Какой класс удалить: ").strip()
    if name in school:
        del school[name]
    else:
        print("Ошибка: удаляемого класса нет")
    result = dict(sorted(school.items()))
    print(f"Классы: {result}")
    print(f"Всего учащихся: {sum(school.values())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
