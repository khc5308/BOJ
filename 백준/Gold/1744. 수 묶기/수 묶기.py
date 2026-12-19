import sys
from collections import deque
input = sys.stdin.readline

n = int(input())
arr = []
r = 0
for i in range(n):
    arr.append(int(input()))
arr.sort(reverse=True)
arr = deque(arr)


while 1: # +
    if n > 1 and arr[0] > 1 and arr[1] > 1:
        r+= arr[0] * arr[1]
        arr.popleft()
        arr.popleft()
        n-=2
    elif n > 0 and arr[0] > 0:
        r+= arr[0]
        arr.popleft()
        n-=1
    else:
        break

while 1: # -
    if n > 1:
        r+= arr[-1] * arr[-2]
        arr.pop()
        arr.pop()
        n-=2
    elif n == 1:
        r+=arr[0]
        arr.pop()
        n-=1
    else:
        break
 
print(r)