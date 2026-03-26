def dl(m, n):
    return m % n


for A in range(1000):
    c = 0
    for x in range(1000):
        if ((dl(x, 3) <= (not dl(x, 5))) or (x + A >= 90)) == 1:
            c += 1
    if c == 999:
        print(A)

for A in range(1000):
    c = 0
    for x in range(1000):
        for y in range(1000):
            if ((dl(x, 3) <= (not dl(x, 5))) or (x + A >= 90)) == 1:
                c += 1
    if c == 999**2:
        print(A)



for A in range(1000):
    c = 1
    for x in range(1000):
        if ((dl(x, 3) <= (not dl(x, 5))) or (x + A >= 90)) == 0:
            c = 0
            break
    if c == 1:
        print(A)

for A in range(1000):
    c = 0
    for x in range(1000):
        if ((dl(x, 3) <= (not dl(x, 5))) or (x + A >= 90)) == 1:
            c = 1
            break
    if c == 1:
        print(A)
