import math
n = int(input())

x = list(map(int,input().split()))
sum1 = 0
for i in x:
    sum1 +=i

sum1 = sum1/(n*100)
print(f"{sum1*100:.12f}")

