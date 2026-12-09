x = input()
y = input()

ans = []
for i in range(len(x)):
    if x[i]==y[i]:
        ans.append("0")
    else:
        ans.append("1")
print("".join(ans))