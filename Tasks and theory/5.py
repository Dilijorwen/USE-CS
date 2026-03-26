# def r(n):
#     bi = bin(n)[2:]
#
#     s_bi = bi.count("1") % 2
#     bi = bi + str(s_bi)
#
#     s_bi = bi.count("1") % 2
#     bi = bi + str(s_bi)
#
#     r = int(bi, 2)
#     return r

for n in range(1000):

    bi = bin(n)[2:]

    s_bi = bi.count("1") % 2
    bi = bi + str(s_bi)

    s_bi = bi.count("1") % 2
    bi = bi + str(s_bi)

    r = int(bi, 2)

    if r > 154:
        print(n)

def to_base(num, base):
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    while num:
        digit = num % base
        result = digits[digit] + result
        num //= base
    if result == "":
        return "0"
    else:
        return result