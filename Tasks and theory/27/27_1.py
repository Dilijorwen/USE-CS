f = open("A.txt")
data = []
clusters = [[], [], [], [], [], ]
for line in f:
    x, y = [float(x) for x in line.replace(",", ".").split()]
    data.append((x, y))

    # ниже прописываются условия нахождения кластеров
    if y > 3 and x < 0:
        clusters[0].append((x,y))
    elif y > 3 and x > 0:
        clusters[1].append((x,y))
    else:
        clusters[2].append((x,y))
    data.append((x, y))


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
    return min(m)[1]# max - истинный край, min - центр

def get_cluster(p0, data):
    if p0 not in data:
        return []
    cluster = [p0]
    data.remove(p0)
    neighbors = [p for p in data if dist(p0, p) < 0.5]
    for neighbor in neighbors:
        subcluster = get_cluster(neighbor, data)
        cluster.extend(subcluster)
    return cluster

clusters = []
while data:
    cluster = get_cluster(data[0], data)
    clusters.append(cluster)

print([len(cl) for cl in clusters])
# del clusters[2:9] # Удаляем аномалии
# print([len(cl) for cl in clusters])
# del clusters[3]

centers = [center(cl) for cl in clusters]
print(centers)
Px = sum(x for x, y in centers) / len(centers) * 100000
Py = sum(y for x, y in centers) / len(centers) * 100000

print(abs(Px), abs(Py))
