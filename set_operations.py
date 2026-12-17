from string import ascii_lowercase


def calculate(a, b, c, d):
    universe = set(ascii_lowercase)
    x = (a & b) | c
    not_b = universe - b
    not_c = universe - c
    y = (a - d) | (not_c - not_b)
    return x, y


if __name__ == "__main__":
    a, b, c, d = set("bcho"), set("dfgovy"), set("dejk"), set("abfg")
    x, y = calculate(a, b, c, d)
    print(f"X: {', '.join(sorted(x))}")
    print(f"Y: {', '.join(sorted(y))}")
