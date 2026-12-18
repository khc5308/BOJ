from collections import deque
import sys
input = sys.stdin.readline

n = int(input())
s = list(map(int,input().split()))
a = deque()
for i in range(n):
    a.append((i+1,s[i]))

step = 0
for _ in range(n-1):
    tmp = a.popleft()
    step = tmp[1]
    print(tmp[0], end=" ")
    if step > 0:
        for i in range(abs(step)-1):
            a.append(a.popleft())
    else:
        for i in range(abs(step)):
            a.appendleft(a.pop())
print(a.pop()[0])