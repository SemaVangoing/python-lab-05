if __name__ == "__main__":
    text = input("Введите строку: ")
    vowels = set("аеёиоуыэюя")
    found = set()
    count = 0

    for character in text.casefold():
        if character in vowels:
            count += 1
            found.add(character)

    print(f"Количество гласных: {count}")
    print(f"Различные гласные: {sorted(found)}")
