n = int(input())
x= list(map(int,input().split()))

arr = []
curr = x[0]
count = 1
for i in range(1,n):
    if x[i]==curr:
        count +=1
    else:
        arr.append((curr,count))
        curr = x[i]
        count = 1
arr.append((curr,count))
maxmax = 0
for i in range(1,max(x)+1):
    y = arr
    for a,b in arr:
        if a==i:
            arr.remove((a,b))
    max = arr[0][1]
    pre = arr[0][0]
    for a,b in arr[1:]:
        if pre == b:
            max += b
        else:
            if b>max:
                max = b
                pre = a
            else:
                pre = a
    if maxmax<max:
        maxmax = max
    
    