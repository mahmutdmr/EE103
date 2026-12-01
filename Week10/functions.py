def calc_power(base, exp=2):
    return base ** exp


def make_multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply


def multiply_all(numbers):
    result = 1
    for x in numbers:
        result *= x
    return result


def sum_all(numbers):
    result = 0
    for x in numbers:
        result += x
    return result


def combine_range(n, combiner):
    numbers = list(range(1, n + 1))
    return combiner(numbers)


if __name__ == "__main__":
    print(calc_power(5))
    print(calc_power(5, 3))
    print(calc_power(2, exp=4))
    double = make_multiplier(2)
    triple = make_multiplier(3)
    print(double(5))
    print(triple(5))
    print(combine_range(5, multiply_all))
    print(combine_range(5, sum_all))
    print(combine_range(0, multiply_all))
    print(combine_range(0, sum_all))
