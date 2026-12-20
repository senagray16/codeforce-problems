
count = 0

a = int(input())
b = int(input())
c = int(input())
d = int(input())

f = int(input())

for i in range(1,f+1):222
    if i%a ==0:
        continue
    if i%b == 0:
        continue
    if i%c==0:
        continue
    if i%d==0:
        continue

    count +=1
print(f-count)