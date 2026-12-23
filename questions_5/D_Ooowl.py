t = int(input())

for _ in range(t):
    n,k = map(int,input().split())

    x = input()
    a = x[:-2].count("o")
    print(a)