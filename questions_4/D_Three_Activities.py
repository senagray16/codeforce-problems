t = int(input())

for _ in range(t):
    n = int(input())
    x = list(map(int, input().split()))
    y = list(map(int, input().split()))
    z = list(map(int, input().split()))

    ans1 = (-1, 0)
    ans2 = (-1, 0)
    ans3 = (-1, 0)

    for i in range(n):
        # Candidate indices currently held + new index i
        cands = [idx for idx in (ans1[0], ans2[0], ans3[0], i) if idx != -1]

        best_sum = ans1[1] + ans2[1] + ans3[1]
        best_state = (ans1, ans2, ans3)

        # Try assigning distinct candidate indices to slots 1, 2, 3
        for a in cands:
            for b in cands:
                if b == a:
                    continue
                for c in cands:
                    if c == a or c == b:
                        continue
                    total = x[a] + y[b] + z[c]
                    if total > best_sum:
                        best_sum = total
                        best_state = ((a, x[a]), (b, y[b]), (c, z[c]))

        ans1, ans2, ans3 = best_state

    print(ans1[1] + ans2[1] + ans3[1])