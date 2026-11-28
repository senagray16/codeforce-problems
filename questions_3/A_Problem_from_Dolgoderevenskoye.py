import math

t = int(input())
for _ in range(t):
    x = int(input())

    if x%2==1:
        print("Yes")
    elif (math.isqrt(x)**2==x):
        print("Yes")
    elif (x%4==0):
        print("Yes")
    else:
        print("No")