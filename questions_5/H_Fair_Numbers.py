def is_fair(x):
    temp = x
    while temp > 0:
        d = temp % 10
        if d != 0 and x % d != 0:
            return False
        temp //= 10
    return True

t = int(input())
for _ in range(t):
    x = int(input())
    while not is_fair(x):
        x += 1
    print(x)