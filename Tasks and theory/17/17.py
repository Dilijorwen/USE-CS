def g(nums):
    c = 0
    for num in nums:
        if abs(num) % 10 == 3 or abs(num) % 10 == 5:
            c += 1
    return c

f = open('17.txt', 'r')
a = [int(i) for i in f]

b = []
for i in a:
    if 999 < i < 10000:
        b.append(i)

# print(max(b))
# mx = max(b)
mx = 9982

ans = []
for i in range(len(a) - 2):
    if a[i] * a[i + 1] * a[i + 2] <= mx**3:
        if g(a[i:i+3]) >= 1:
            ans.append(a[i] + a[i + 1] + a[i + 2])
print(len(ans), max(ans))

# 17_1.txt
# count = 0
# sm = 0
#
# for i in range(len(a)):
#     if a[i] % 2 != 0:
#         sm += a[i]
#         count += 1
#
# avg = sm/count
#
# c = 0
# mx = -(10**10)
# for i in range(len(a) - 2):
#     if (a[i]>=0 and a[i+2]>=0) or (a[i]<0 and a[i+2]<0):
#         mx = max(mx, a[i] + a[i+1])
#         c += 1
# print(c, mx)

