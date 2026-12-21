max = 10**(10**5)

arr = []
for i in range(max+1):
    arr.append(True)

arr[0] = False
arr[1] = False

for i in range(2,max+1):
    if arr[i]==True:
        for j in range(i*2,max+1,i):
            arr[j] = False

t = int(input())

def check(a):
    a = list(str(a))
    if "0" in a:
        return False
    elif "1" in a:
        return False
    return True
for _ in range(t):
    n = int(input())
    start = 10**(n-1) + 10**(n-1)
    end = 10**(n)
    if n==1:
        print(-1)
        continue
    a = arr[start:end].index(True)
    f = check(start+a)
    while(not f):
        start = start + a+1
        a = arr[start:end].index(True)
        f = check(start + a)
    print(start + a)