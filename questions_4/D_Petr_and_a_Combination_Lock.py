n = int(input())

arra = []
su = 0
for _ in range(n):
    x = int(input())
    su +=x
    arra.append(x)

arra.sort()
a = -1
i=0
j=su
f = 0
while(a<n):
    if i==j or i+j==360:
        f = 1
        print("YES")
        break
    else:
        a+=1
        if a<n:
            i +=arra[a]
            j -=arra[a]
if f==0:
    print("NO")