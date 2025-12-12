# def f(x, y): # x - число откуда идем, y - куда идем
#     if x > y:
#         return 0
#     elif x == y:
#         return 1
#     else:
#         return f(x+1, y) + f(x*2, y)
#
# print(f(2, 9))

# # Решение если нужно пройти через какое-то число(здесь 9)
# def f(x, y): # x - число откуда идем, y-куда идем
#     if x > y:
#         return 0
#     elif x == y:
#         return 1
#     else:
#         return f(x+1, y) + f(x*2, y)
#
# print(f(2, 4)*f(4, 9))

# def f(x, y, z): # x - число откуда идем, y - куда идем, z - число через которое не должны пройти
#     """
#     Практичнее
#     """
#     if x > y or x == z:
#         return 0
#     elif x == y:
#         return 1
#     else:
#         return f(x+1, y, z) + f(x*2, y, z)
#
# print(f(2, 4, 7)*f(4, 9, 7) + f(2, 7, 4)*f(7, 9, 4))


# # Решение если нужно чтобы кратных 3 чисел в пути было не больше 5
# def f(x, y, k): # x - число откуда идем, y - куда идем, k - счетчик условия
#     if x % 3 == 0:
#         k+=1
#     if x > y or k > 1:
#         return 0
#     elif x == y:
#         return 1
#     else:
#         return f(x+1, y, k) + f(x*2, y, k)
# 
# print(f(2, 9, 0))


# def f(x, y, h):
#     if x > y:
#         return 0
#     elif x == y and h == 13:
#         return 1
#     else:
#         return f(x + 1, y, h + 1) + f(x * 2, y, h + 1)