n = int(input())

if n%2==1:
    print(0)
else:
    a = n/2
    if a%2==0:
        a = a -1
    a = a//2
    print(int(a))