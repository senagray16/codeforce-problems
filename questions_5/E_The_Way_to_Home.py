n,k = map(int,input().split())

x=list(input())

i = 0
count=0
while(i!=n-1):
    a = x[i+1:i+1+k]
    a = a[::-1]
    if a==[]:
        break
    if "1" in a:
        b = a.index("1")
    else:
        count = -1
        break
    i += (k-b)
    count+=1
print(count)lll