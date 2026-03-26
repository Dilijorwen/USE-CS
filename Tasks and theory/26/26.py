from itertools import *

for n in range(12):
    x = product("012", repeat=n)
    cnt = 0
    for s in x:
        print(s)
        sm = sum(list(map(int, s)))
        if int(s) % sm == 0:
            cnt+=1
print(cnt)