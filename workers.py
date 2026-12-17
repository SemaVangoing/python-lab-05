def show_workers(workers):
    if not workers:
        print("Список работников пуст")
        return
    for number, worker in enumerate(workers, start=1):
        print(f"{number}. {worker['name']} — {worker['post']}, {worker['year']}")


def select_workers(workers, reference_year, period):
    selected = []
    for worker in workers:
        experience = reference_year - worker["year"]
        if experience > period:
            selected.append((worker, experience))
    if selected:
        for worker, experience in selected:
            print(f"{worker['name']}: {experience}")
    else:
        print("Работники с таким стажем не найдены")


def main():
    try:
        reference_year = int(input("Отчётный год: "))
        if not 1 <= reference_year <= 9999:
            raise ValueError
    except ValueError:
        print("Ошибка: отчётный год — целое число от 1 до 9999")
        return 1

    workers = []
    print("Команды: add, list, select N, help, exit")
    while True:
        parts = input("Команда: ").split()
        if parts:
            parts[0] = parts[0].casefold()
        match parts:
            case []:
                continue
            case ["exit"]:
                return 0
            case ["add"]:
                name = input("Фамилия и инициалы: ").strip()
                post = input("Должность: ").strip()
                year_text = input("Год приёма: ")
                try:
                    year = int(year_text)
                    if not name or not post or not 1 <= year <= reference_year:
                        raise ValueError
                except ValueError:
                    print("Ошибка: заполните поля и проверьте год приёма")
                    continue
                workers.append({"name": name, "post": post, "year": year})
                workers.sort(key=lambda worker: worker["name"].casefold())
                print("Запись добавлена")
            case ["list"]:
                show_workers(workers)
            case ["select", text]:
                try:
                    period = int(text)
                    if period < 0:
                        raise ValueError
                except ValueError:
                    print("Ошибка: стаж должен быть целым неотрицательным")
                    continue
                select_workers(workers, reference_year, period)
            case ["help"]:
                print("add — добавить работника")
                print("list — вывести записи по алфавиту")
                print("select N — стаж строго больше N")
                print("exit — завершить программу")
            case _:
                print("Неизвестная команда или неверное число аргументов")


if __name__ == "__main__":
    raise SystemExit(main())
