def read_nonnegative(prompt):
    number = int(input(prompt))
    if number < 0:
        raise ValueError
    return number


def main():
    try:
        attempts = read_nonnegative("Количество смен: ")
    except ValueError:
        print("Ошибка: количество смен должно быть целым неотрицательным")
        return 1

    totals = {}
    for _ in range(attempts):
        brigade = input("Обозначение бригады: ").strip()
        try:
            pieces = read_nonnegative("Число деталей: ")
            if not brigade:
                raise ValueError
        except ValueError:
            print("Ошибка: обозначение пусто или число деталей неверно")
            continue
        totals[brigade] = totals.get(brigade, 0) + pieces

    try:
        threshold = read_nonnegative("Порог k: ")
    except ValueError:
        print("Ошибка: порог должен быть целым неотрицательным")
        return 1

    totals = dict(sorted(totals.items()))
    selected = {name: count for name, count in totals.items() if count >= threshold}
    print(f"Накоплено: {totals}")
    print(f"Отбор: {selected}")
    if not selected:
        print("Совпадений нет")
    print(f"Всего деталей: {sum(totals.values())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
