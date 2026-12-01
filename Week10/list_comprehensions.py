def take_cube(L):
    result = []
    for x in L:
        if x % 2 == 0:
            result.append(x ** 3)
    return result


if __name__ == "__main__":
    print(take_cube([2, 3, 1]))


def take_cube(L):
    return [x ** 3 for x in L if x % 2 == 0]


if __name__ == "__main__":
    print(take_cube([2, 3, 1]))


def eliminate_integers(L):
    result = []
    for x in L:
        if type(x) != int:
            result.append(x)
    return result


if __name__ == "__main__":
    print(eliminate_integers([1, "hello", 3.5, 7]))


def eliminate_integers(L):
    return [x for x in L if type(x) != int]


if __name__ == "__main__":
    print(eliminate_integers([1, "hello", 3.5, 7]))
