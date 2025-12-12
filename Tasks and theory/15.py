for A in range(1000):
    c = 0
    for x in range(1000):
        if ((dl(x, 3) <= (not dl(x, 5))) or (x + A >= 90)) == 1:
            c += 1
    if c == 999:
        print(A)
        break