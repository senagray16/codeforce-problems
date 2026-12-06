a  = int(input())

x = list(map(int,input().split()))
sum = 0
for i in x:
    sum +=i
b = int(input())
result = -1
for i in range(b):
    start,end = list(map(int,input().split()))
    if result != -1:
        continue
    elif sum>=start and sum<=end:
        result = sum
    elif sum<start:
        result = start
print(result)
