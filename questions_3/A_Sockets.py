filter, devices, socket = map(int,input().split())

socketp = list(map(int,input().split()))
socketp.sort(reverse=True)
num = -1
while(devices-socket>0):
    num +=1
    socket-=1
    if num>=len(socketp):
        break
    devices -=socketp[num]
if devices-socket>0:
    print(-1)
else:
    print(num+1)