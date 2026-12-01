from copy import deepcopy


def remove_odds(L):
    return [x for x in L if x % 2 == 0]


def scale_list(L, coefficient):
    return [x * coefficient for x in L]


if __name__ == "__main__":
    full_name = input("Enter your full name: ")
    student_id = input("Enter your student ID: ")
    instructor = (full_name, student_id)
    read_full_name = instructor[0]
    list_full_name = read_full_name.split()
    full_name_sorted = sorted(list_full_name)
    print(full_name_sorted)
    list_full_name.reverse()
    print(" ".join(list_full_name))

    L1 = ["Anna", "Bell", ("age", 40), ["gender", "female"]]
    L2 = L1
    L1[0] = "Emma"
    print("Alias:", L1, L2)
    L3 = L1.copy()
    L1[1] = "Smith"
    L1[3][1] = "unknown"
    print("Shallow copy:", L1, L3)
    L4 = deepcopy(L1)
    L1[0] = "John"
    L1[3][1] = "male"
    print("Deep copy:", L1, L4)
    print(remove_odds(list(range(1, 100))))
    print(scale_list(list(range(5, 26)), 2))
