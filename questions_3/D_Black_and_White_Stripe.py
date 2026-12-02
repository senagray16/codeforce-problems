t = int(input())

for _ in range(t):
    n,k = map(int,input().split())
    y = list(input())
    
    i = 0
    j = 1
    b = n+2
    a = 0
    if y[i]=="W":
        a +=1

    if n==1:
        print(a)
        continue
    if k==1:
        b = a

    while(j<n):
        if j-i<k:
            if y[j]=="W":
                a += 1
            j +=1

            if j-i==k:
                if a<b:
                    b = a
        else:
            if y[j]=="W":
                a +=1

            if y[i]=="W":
                a -=1
            
            if a<b:
                b = a
            i +=1
            j +=1
            
    print(b)  
