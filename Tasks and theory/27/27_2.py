f = open("B.txt", "r")

data = []
clusters = [[], [], []] # Кол-во скобок внутри основной скобки зависит от кол-во кластеров изображенных в excel

for line in f:
    x, y = [float(x) for x in line.replace(",", ".").split()]

    # ниже прописываются условия нахождения кластеров
    if y > 3 and x < 0:
        clusters[0].append((x,y))
    elif y > 3 and x > 0:
        clusters[1].append((x,y))
    else:
        clusters[2].append((x,y))
    data.append((x, y))

print(data)

def dist(p0, p1):
    x1, y1 = p0
    x2, y2 = p1
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5

def center(cluster):
    m = []
    for p in cluster:

        m.append(
            [sum(dist(p, p0) for p0 in cluster), p]
        )
    return min(m)[1]

print(*[len(cl) for cl in clusters])

centers = [center(cl) for cl in clusters]
print(centers)
Px = sum(x for x, y in centers) / len(centers) * 10000
Py = sum(y for x, y in centers) / len(centers) * 10000

print(abs(Px), abs(Py))
