from itertools import *

s = '01234567'
c = 0
for x in permutations(s): # permutations 'перестановка', product 'перебор'
    # for x in product(s, repeat=n):
    a = ''.join(x)
    if a[0] != "0" and a.count("4") == 2:
        z = a.replace("4", "x")
        z = z.replace("0", "o")
        z = z.replace("1", "o")
        z = z.replace("2", "o")
        z = z.replace("3", "o")
        z = z.replace("4", "o")
        if "xx" not in z:
            r_x = z.rfind("x")
            l_x = z.find("x")
            z_mini = z[l_x:r_x+1]
            o = z_mini.find("o")
            if o == -1 and len(set(a)) == len(a) - 1:
                c += 1
print(c)



a = "01234567"

for s1 in a:
    for s2 in a:
        for s3 in a:
            for s4 in a:
                for s5 in a:
                    for s6 in a:
                        s = s1 + s2 + s3 + s4 + s5 + s6



