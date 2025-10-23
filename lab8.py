
import random

n = int(input("Enter n: "))

a = []
b = []
c = []

for i in range(n):
    a.append(random.randint(1, 500))
    b.append(random.randint(1, 500))

for i in range(n):
    if a[i] not in c:
        c.append(a[i])
    if b[i] not in c:
        c.append(a[i])

for i in c:
    print(i)
