if __name__ == "__main__":
    first = input("Первая строка: ")
    second = input("Вторая строка: ")
    common = set(first) & set(second)
    print(f"Общие символы: {sorted(common)}")
