import math

a,b,c = map(int,input().split())

last = (a*c)-b
start = (last-((c-1)*b))
ans =math.ceil(start/b)

print(ans)