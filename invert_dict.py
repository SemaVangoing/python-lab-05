if __name__ == "__main__":
    try:
        attempts = int(input("Количество пар: "))
        if attempts < 0:
            raise ValueError
    except ValueError:
        print("Ошибка: количество пар должно быть целым неотрицательным")
        raise SystemExit(1)

    direct = {}
    for _ in range(attempts):
        key_text = input("Целый ключ: ")
        value = input("Значение: ").strip()
        try:
            key = int(key_text)
        except ValueError:
            print("Ошибка: ключ должен быть целым")
            continue

        if not value:
            print("Ошибка: значение пусто")
        elif key in direct:
            print("Ошибка: ключ уже существует")
        elif value in direct.values():
            print("Ошибка: значение уже существует")
        else:
            direct[key] = value

    inverse = {value: key for key, value in direct.items()}
    print(f"Исходный словарь: {direct}")
    print(f"Обратный словарь: {inverse}")
