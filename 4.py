l1 =[]
for i in range(10):
    l1.append(2*i)
print(l1)

l2 =[2*i for i in range(10) if i >= 5]
print(l2)

l4 = [i for i in range(1,100) if i % 2 == 0]
print(l4)

import math

angulos = [3.14, 0, 1.72, 2*3.14]

senos = [math.sin(i) for i in angulos]

print(senos)