t = int(input())

for _ in range(t):
    n = int(input())
    x = input()

    i = 0
    j = n-1

    count = 0
    while(i<=j):
        if x[i]!=x[j]:
            count += 1
        i += 1
        j -= 1

    mi = count
    if n%2==0:
        ma = count + n-(2*count)
    else:
        ma = count + n-(2*count) 

    if n%2==1:
        b = ""
        for i in range(n+1):
            if i>=mi and i<=ma:
                b += "1"
            else:
                b += "0"
        print(b)
    else:
        b = ""
        f = mi%2
        for i in range(n+1):
            if i>=mi and i<=ma and i%2==f:
                b+="1"
            else:
                b += "0"
        print(b)
