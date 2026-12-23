import math

t = int(input())

arr = []
max = int(math.sqrt(10**9)) + 1
for i in range(max):
    arr.append(True)

arr[0] = False
arr[1] = False

for i in range(2, int(math.sqrt(max)) + 1):
    if arr[i] == True:
        for j in range(i * 2, max, i):
            arr[j] = False

arr2 = []
for i in range(max):
    if arr[i]:
        arr2.append(i)

for _ in range(t):
    n = int(input())
    dik = {}
    num = n
    i = 0
    f = 0
    while num != 1:
        a = arr2[i]
        while num % a != 0:
            i += 1
            if i >= len(arr2) or arr2[i] * arr2[i] > num:
                f = 1
                break
            a = arr2[i]

        if f == 1:
            dik[num] = dik.get(num, 0) + 1
            break

        if a in dik:
            dik[a] += 1
        else:
            dik[a] = 1

        num //= a

    ans = 0
    while dik:
        a = min(dik.values())
        num = 1
        re = []
        for i in dik.keys():
            dik[i] -= a
            num *= i

            if dik[i] == 0:
                re.append(i)

        for i in re:
            del dik[i]

        ans += num * a
    print(ans)