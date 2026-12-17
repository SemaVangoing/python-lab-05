from datetime import date


def read_birth(text, reference_year):
    parts = text.split(".")
    if [len(part) for part in parts] != [2, 2, 4] or not all(
        part.isascii() and part.isdecimal() for part in parts
    ):
        raise ValueError("требуется дата в формате ДД.ММ.ГГГГ")
    day, month, year = map(int, parts)
    if year > reference_year:
        raise ValueError("год рождения позже отчётного")
    try:
        date(year, month, day)
    except ValueError:
        raise ValueError("некорректная календарная дата") from None
    return [day, month, year]


def read_record(reference_year):
    name = input("Фамилия и имя: ").strip()
    phone = input("Телефон: ").strip()
    birth_text = input("Дата рождения: ").strip()
    if len(name.split(maxsplit=1)) != 2:
        raise ValueError("введите фамилию и имя")
    if len(phone) < 3 or not (phone.isascii() and phone.isdecimal()):
        raise ValueError("телефон должен содержать не менее трёх цифр 0–9")
    return {"name": name, "phone": phone,
            "birth": read_birth(birth_text, reference_year)}


def show_records(records):
    for index, record in enumerate(records, start=1):
        day, month, year = record["birth"]
        print(f"{index}. Фамилия и имя: {record['name']}")
        print(f"Телефон: {record['phone']}")
        print(f"Дата рождения: {day:02d}.{month:02d}.{year:04d}")


def main():
    try:
        reference_year = int(input("Отчётный год: "))
        if not 1 <= reference_year <= 9999:
            raise ValueError
    except ValueError:
        print("Ошибка: отчётный год — целое число от 1 до 9999")
        return 1

    records = []
    print("Команды: add, list, select МЕСЯЦ, help, exit")
    while True:
        parts = input("Команда: ").split(maxsplit=1)
        if parts:
            parts[0] = parts[0].casefold()
        match parts:
            case []:
                continue
            case ["exit"]:
                return 0
            case ["add"]:
                try:
                    record = read_record(reference_year)
                except ValueError as error:
                    print(f"Ошибка: {error}")
                    continue
                records.append(record)
                records.sort(key=lambda row: row["name"].casefold().split(maxsplit=1))
                print("Запись добавлена")
            case ["list"]:
                if not records:
                    print("Список пуст")
                else:
                    show_records(records)
            case ["select"]:
                print("Ошибка: укажите месяц")
            case ["select", month_text]:
                try:
                    month = int(month_text)
                    if not 1 <= month <= 12:
                        raise ValueError
                except ValueError:
                    print("Ошибка: месяц — целое число от 1 до 12")
                    continue
                matching = [row for row in records if row["birth"][1] == month]
                if not records:
                    print("Список пуст")
                elif not matching:
                    print("Совпадений нет")
                else:
                    show_records(matching)
            case ["help"]:
                print("add — добавить запись")
                print("list — показать записи")
                print("select МЕСЯЦ — отобрать записи по месяцу рождения")
                print("exit — завершить программу")
            case _:
                print("Неизвестная команда или неверное число аргументов")


if __name__ == "__main__":
    raise SystemExit(main())
