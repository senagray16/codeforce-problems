import math

n,k = map(int,input().split())

arr = []
for i in range(n+1):
    arr.append(True)

arr[0] = False
arr[1] = False

for i in range(math.floor(math.sqrt(n))+1):
    if arr[i]==True:
        a = i
        b = i
        j = 2
        a = j*b
        while(a<n+1):
            arr[a] = False
            j +=1
            a = b*j
nums = []
for i in range(n+1):
    if arr[i]==True:
        nums.append(i)

count = 0
for i in range(1,len(nums)):
    sum = nums[i-1]+nums[i]+1
    if sum>n:
        break
    if sum in nums:
        count +=1
if count>=k:
    print("YES")
else:
    print("NO")
    