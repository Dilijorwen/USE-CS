# f = [0] * 42
#
# for n in range(len(f)):
#     if n < 3:
#         f[n] = 2
#     if n > 2 and n % 2== 0:
#         f[n] = f[n-2] + f[n-1] - n
#     if n > 2 and n % 2 != 0:
#         f[n] = f[n-1] - f[n-2] + 2 * n
#
# print(f[32])

# f = [0] * 15
#
# for n in range(len(f)):
#     f[1] = 1
#     f[2] = 3
#     if n > 2:
#         f[n] = f[n-1]*n + f[n-2] * (n-1)
# print(f[5])

# f = [0] * 2000  # 1900 - взяли максимальное значение из условий функций и условия задачи. И добавили 100
#
# for n in reversed(range(len(f))):  # reversed пишем только в случае, если значения на месте троеточия увеличивается f(...)
#     if n >= 1900:
#         f[n] = n  # Если перед скобками стоят буква функции(f, g, ...), то скобки становятся квадратными
#     if n < 1900 and n % 3 != 0:
#         f[n] = n * f[n + 1]
#     if n < 1900 and n % 3 == 0:
#         f[n] = n * f[n + 2]/3
#
# print(f[1875] / f[1880])

# f = [0] * 100
#
# for n in range(len(f)):
#     if n < 3:
#         f[n] = 1
#     if n > 2:
#         for i in range(1, n):# сигма
#             f[n] += f[i] # сигма
# print(f[18])


# f = [0] * 2000110
# g = [0] * 2000110
#
# for n in reversed(range(len(f))): # считаю первой f, потому что g зависит от f
#     if n > 1_000_000:
#         f[n]= n
#     if n <= 1_000_000:
#         f[n] = n + f[2*n]
#
# for n in range(1, len(f)):
#     g[n] = f[n]//n
#
# target = g[1000]
# c = 0
# for i in g:
#     if i == target:
#         c += 1
# print(c)

