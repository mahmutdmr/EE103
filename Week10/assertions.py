def pairwise_mult(L1, L2):
    for x in L1:
        assert type(x) == int, "L1 must contain integers"
    for x in L2:
        assert type(x) == int, "L2 must contain integers"
    result = []
    for i in range(len(L1)):
        result.append(L1[i] * L2[i])
    return result


def years_to_days(age_text):
    try:
        age = int(age_text)
    except ValueError:
        print("Invalid number!")
        return None
    assert age >= 0, "Age cannot be negative"
    return age * 365


if __name__ == "__main__":
    print(pairwise_mult([4, 5, 6], [1, 2, 3]))
    try:
        print(pairwise_mult([4, 5, 6], [1, "2", 3]))
    except AssertionError as error:
        print(type(error).__name__, error)
    for age_text in ["20", "hello", "-5"]:
        try:
            print(years_to_days(age_text))
        except AssertionError as error:
            print(type(error).__name__, error)
