import functions


def multiply_all(numbers):
    result = 1
    try:
        for x in numbers:
            result *= int(x)
    except (ValueError, TypeError):
        print("Invalid input!")
        return None
    return result


def sum_all(numbers):
    result = 0
    try:
        for x in numbers:
            result += int(x)
    except (ValueError, TypeError):
        print("Invalid input!")
        return None
    return result


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return float("inf")


def print_half(L):
    for x in L:
        try:
            print(x / 2)
        except Exception:
            continue


def pairwise_mult(L1, L2):
    result = []
    for i in range(len(L1)):
        if type(L1[i]) == str or type(L2[i]) == str:
            raise ValueError("Lists cannot contain strings")
        result.append(L1[i] * L2[i])
    return result


if __name__ == "__main__":
    try:
        print(functions.multiply_all(["3", "4", "5", "6"]))
    except TypeError as error:
        print(type(error).__name__, error)
    print(multiply_all(["3", "4", "5", "6"]))
    print(sum_all(["3", "4", "5", "6"]))
    try:
        print(10 / 0)
    except ZeroDivisionError as error:
        print(type(error).__name__, error)
    print(divide(10, 0))
    print(divide(10, 2))
    try:
        for x in [4, "8", 10]:
            print(x / 2)
    except TypeError as error:
        print(type(error).__name__, error)
    print_half([4, 8, 10])
    print_half([4, "8", 10])
    print(pairwise_mult([4, 5, 6], [1, 2, 3]))
    try:
        print(pairwise_mult([4, 5, 6], [1, "2", 3]))
    except ValueError as error:
        print(type(error).__name__, error)
