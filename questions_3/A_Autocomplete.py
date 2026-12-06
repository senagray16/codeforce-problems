n= input()
a = int(input())

li = n
for i in range(a):
    x = input()
    if n==x:
        li = n
        break
    if x[:len(n)]==n:
        if li==n:
            li = x
        else:
            if li>x:
                li = x
print(li)
    
