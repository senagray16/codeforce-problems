n = int(input())

a = 1
b = n
while(b!=1):
    if b%2==1:
        a +=1
        b = b//2
    else:
        b = b//2
print(a)