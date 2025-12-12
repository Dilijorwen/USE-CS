print("Задание 19")


def F1(x, p):
    if x >= 46 and p == 3:
        return 1

    elif x < 46 and p == 3:
        return 0

    elif x >= 46:
        return 0

    else:
        if p % 2 != 0:
            return all([F1(x + 1, p + 1), F1(x * 3, p + 1)])  # может быть и any если не при любых ходах
        else:
            return any([F1(x + 1, p + 1), F1(x * 3, p + 1)])


for s in range(1, 46):
    if F1(s, 1):
        print(s)

# print("\nЗадание 20")
#
#
# def F2(x, p):
#     if x >= 54 and p == 4:
#         return 1
#
#     elif x < 54 and p == 4:
#         return 0
#
#     elif x >= 54:
#         return 0
#
#     else:
#         if p % 2 == 0:
#             return all([F2(x + 1, p + 1), F2(x * 2, p + 1)])  # может быть и any если не при любых ходах
#         else:
#             return any([F2(x + 1, p + 1), F2(x * 2, p + 1)])
#
#
# for s in range(1, 54):
#     if F2(s, 1):
#         print(s)
#
# print("\nЗадание 21")
#
#
# def F3(x, p):
#     if x >= 54 and (p == 3 or p == 5):
#         return 1
#
#     elif x < 54 and p == 5:
#         return 0
#
#     elif x >= 54:
#         return 0
#
#     else:
#         if p % 2 != 0:
#             return all([F3(x + 1, p + 1), F3(x * 2, p + 1)])
#         else:
#             return any([F3(x + 1, p + 1), F3(x * 2, p + 1)])
#
#
# def G3(x, p):
#     if x >= 54 and p == 3:
#         return 1
#
#     elif x < 54 and p == 3:
#         return 0
#
#     elif x >= 54:
#         return 0
#
#     else:
#         if p % 2 != 0:
#             return all([G3(x + 1, p + 1), G3(x * 2, p + 1)])
#         else:
#             return any([G3(x + 1, p + 1), G3(x * 2, p + 1)])
#
#
# for s in range(1, 54):
#     if F3(s, 1):
#         print(s)
#
# print("---------------")
#
# for s in range(1, 54):
#     if G3(s, 1):
#         print(s, "- Это значение нужно исключить из значений выше в этом задании")
