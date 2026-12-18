import math

t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))

    a = 10 - n
    b = int(math.factorial(a)/(math.factorial(a-2)*math.factorial(2)))*6

    print(b)