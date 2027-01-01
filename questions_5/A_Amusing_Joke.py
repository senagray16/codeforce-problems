x = input()
y = input()
z = input()

a = len(x)
b = len(y)
c = len(z)
if a+b!=c:
    print("NO")
else:
    h = 0
    for i in range(a):
        if not x[i] in z:
            h = 1
        else:
            z = z[:z.index(x[i])]+z[z.index(x[i])+1:]
    for j in range(b):
        if not y[j] in z:
            h = 1
        else:
            z = z[:z.index(y[j])]+z[z.index(y[j])+1:]
    if h==1:dddd
        print("NO")
    else:
        print("YES")
