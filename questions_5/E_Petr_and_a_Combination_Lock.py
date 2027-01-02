from collections import deque
n = int(input())

li = deque()
for _ in range(n):
    a = int(input())
    li.append(a)



total = 0
for i in li:
    total += i
def backtrucing(a,path):
    if len(path)==k:
        ans.append(path[:])
        return
    for i in range(a,n):
        path.append(li[i])
        backtrucing(i+1,path)
        path.pop()
    
for i in range(n):
    ans = []
    k = i
    backtrucing(0,[])
    

    breaker = 0
    
    for i in ans:
        su = 0
        for j in i:
            su+=j

        su2 = total-su

        if (su2-su)%360==0:
            breaker =1
            break
    if breaker==1:
        break

if breaker==1:
    print("YES")
else:
    print("NO")
    
    

