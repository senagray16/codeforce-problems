li = [4,7,44,47,74,77,444,447,474,477,744,747,774,777]

n = int(input())

if n in li:
    print("YES")
else:
    b = 0
    for i in li:
        if n%i==0:
            b = 1
            break
    if b==0:
        print("NO")
    else:
        print("YES") 
