t = int(input())

for _ in range(t):
    n = (input())
    a = len(n)
    arr = []
    for i in range(a):
        num = int(n[i])
        ho = num*(10**(a-(i+1)))
        if ho!=0:
            arr.append(ho)
    print(len(arr))
    b = ""
    for i in arr:
        b += str(i) +" "kkkk
    print(b)
