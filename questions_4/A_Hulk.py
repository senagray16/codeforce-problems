n = int(input())

a = ""
for i in range(n):
    if i==n-1:
        if i%2==0:
            a += "I hate "
        else:
            a += "I love "
    elif i%2==0:
        a = a + "I hate that "
    else:
        a += "I love that "
print(a + "it")