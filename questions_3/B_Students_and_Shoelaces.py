n,m = map(int,input().split())
dik = {}

for i in range(m):
    a, b = map(int,input().split())

    if a in dik.keys():
        dik[a].append(b)
    else:
        dik[a] = [b]


    if b in dik.keys():
        dik[b].append(a)
    else:
        dik[b] = [a]

y = dik.copy()
for i in dik.keys():
    if len(dik[i])>1:
        y.pop(i)

num = 0
a = []

for i in y.values():
    if i not in a:
        num +=1
        a.append(i)
print(num)


    

