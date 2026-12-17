t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int,input().split()))


    odd = []
    even = []
    for i in range(2*n):
        if x[i]%2==0:
            even.append(i)
        else:
            odd.append(i)

    final = []
    for i in range(1,len(odd),2):
        final.append((odd[i-1],odd[i]))

    for i in range(1,len(even),2):
        final.append((even[i-1],even[i]))
    if len(final)==n:
        final.pop()

    for i,j in final:
        print(i+1,j+1)