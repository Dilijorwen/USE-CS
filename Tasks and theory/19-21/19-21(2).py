print("Задание 19")
def F1(x, y, p):
    if x + y >= 75 and p == 3:
        return True
    elif x + y < 75 and p == 3:
        return False
    elif x + y >= 75:
        return False
    else:
        if p % 2 != 0: # 0 or 1 or 0 or 0 or 1;     any([0, 1, 0, 0, 1])
            return any([F1(x, y, p + 1), F1(x + y, y, p + 1), F1(x, y + 1, p + 1), F1(x, y + x, p + 1)])
        else:
            return any([F1(x + 1, y, p + 1), F1(x + y, y, p + 1), F1(x, y + 1, p + 1), F1(x, y + x, p + 1)])

for s in range(1, 68):
    if F1(s, 7, 1):
        print(s)


print("\nЗадание 20")
def F2(x, y, p):
    if x + y >= 75 and p == 4:
        return True
    elif x + y < 75 and p == 4:
        return False
    elif x + y >= 75:
        return False
    else:
        if p % 2 == 0:
            return all([F2(x + 1, y, p + 1), F2(x + y, y, p + 1), F2(x, y + 1, p + 1), F2(x, y + x, p + 1)])
        else:
            return any([F2(x + 1, y, p + 1), F2(x + y, y, p + 1), F2(x, y + 1, p + 1), F2(x, y + x, p + 1)])

for s in range(1, 68):
    if F2(s, 7, 1):
        print(s)

print("\nЗадание 21")
def F3(x, y, p):
    if x + y >= 75 and (p == 3 or p == 5):
        return True
    elif x + y < 75 and p == 5:
        return False
    elif x + y >= 75:
        return False
    else:
        if p % 2 != 0:
            return all([F3(x + 1, y, p + 1), F3(x + y, y, p + 1), F3(x, y + 1, p + 1), F3(x, y + x, p + 1)])
        else:
            return any([F3(x + 1, y, p + 1), F3(x + y, y, p + 1), F3(x, y + 1, p + 1), F3(x, y + x, p + 1)])

def G3(x, y, p):
    if x + y >= 75 and p == 3:
        return True
    elif x + y < 75 and p == 3:
        return False
    elif x + y >= 75:
        return False
    else:
        if p % 2 != 0:
            return all([G3(x + 1, y, p + 1), G3(x + y, y, p + 1), G3(x, y + 1, p + 1), G3(x, y + x, p + 1)])
        else:
            return any([G3(x + 1, y, p + 1), G3(x + y, y, p + 1), G3(x, y + 1, p + 1), G3(x, y + x, p + 1)])

for s in range(1, 68):
    if F3(s, 7, 1):
        print(s)
print("---------------")
for s in range(1, 68):
    if G3(s, 7, 1):
        print(s, "- Это значение нужно исключить из значений выше в этом задании")