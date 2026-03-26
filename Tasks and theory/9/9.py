f = open("9.txt")
c = 0
for s in f:
    a = list(map(int, s.split()))
    b = [x for x in a if abs(x) % 10 == 3]
    if len(b) > 0:
        n = sorted(a)
        buff = n[1] - n[0]
        for i in range(len(n) - 1):
            if n[i+1] - n[i] != buff:
                break
        else:
            c+=1
print(c)
# print(k)