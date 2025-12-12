from itertools import *

def f1(w, x, y, z):
    return (x or not(y)) and not(x == z) and w


for a1, a2, a3, a4 in product([0, 1], repeat=4):
    t = {(a1, 0, 0, 1), (0, 0, 1, 1), (0, a2, a3, a4)}

    for p in permutations('wxyz'):

        if [f1(**dict(zip(p, r))) for r in t] == [1, 1, 1]: print(*p)
print('\n')


# №4
print ("x y z w")
for x in range (0, 2):
    for y in range (0, 2):
        for z in range (0, 2):
            for w in range (0, 2):
                    if (((x and not(y)) <= (z and w)) and ((y <= z) or (w <= x)))==0:
                        print (x, y, z, w)
