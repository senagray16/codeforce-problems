t = int(input())

def arrayer(start,end):
    arr = []
    for i in range(start,end+1):
        arr.append(i)
    return arr
for _ in range(t):
    siz, num = map(int,input().split())

    start = 1
    end = siz
    if siz==1:
        print(num)
        continue
    short = (end*(end+1))//2
    if short>num:
        print(-1)
        continue

    elif short==num:
        arr = arrayer(start,end)
        b = ""
        for i in arr:
            b += str(i)+" "
        print(b)
    else:
        a = num-short
        n = siz

        summable = a//n
        start += summable
        end += summable

        short = ((end*(end+1))//2)-((start*(start-1))//2)
        a = num-short

        arr = arrayer(int(start),int(end))
        for i in range(n):
            if i>=n-a:
                arr[i]+=1
        a = ""
        for i in arr:
            a = a + str(i) + " "
        print(a)
        