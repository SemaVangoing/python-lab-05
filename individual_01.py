from string import ascii_lowercase


def calculate(a, b, c, d):
    universe = set(ascii_lowercase)
    if not all(values <= universe for values in (a, b, c, d)):
        raise ValueError("Исходные множества должны входить в U")

    x = (a | b) & d
    y = ((universe - a) & d) | (c - b)
    return x, y


if __name__ == "__main__":
    a, b, c, d = set("bknoq"), set("abku"), set("op"), set("amnyz")
    try:
        x, y = calculate(a, b, c, d)
    except ValueError as error:
        print(f"Ошибка: {error}")
        raise SystemExit(1)
    print(f"X: {', '.join(sorted(x)) or '∅'}")
    print(f"Y: {', '.join(sorted(y)) or '∅'}")
