n, m, a, b = map(int,input().split())
rupels = 0
if b/m < a:
    if n>=m:
        l = n//m
        rupels = b*l

        if n-(m*l) != 0:
            rupels += min(((n-(m*l)) * a),(b))
    else:
        i = n*a
        j = b
        rupels = min(i,j)
else:
    rupels = a * n
print(rupels)