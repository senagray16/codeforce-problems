import math

def prime(a):
    if a==2:
        return True
    if a==3:
        return True 
    for i in range(2,int(math.sqrt(a))+1):
        if a%i == 0:
            return False
    return True

t = int(input())

for _ in range(t):
    d = int(input())

    a = 1+d
    f = prime(a)
    while(not f):
        a = a+1
        f = prime(a)
    ans1 = a
    a = a + d
    f = prime(a)
    while(not f):
        a = a + 1
        f = prime(a)
    ans2 = a
    print(ans1*ans2)
