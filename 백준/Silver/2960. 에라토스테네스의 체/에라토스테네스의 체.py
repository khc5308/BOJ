import sys
input = sys.stdin.readline
n,k = map(int,input().split())

prime = [1 for i in range(n+1)]
prime[0], prime[1] = 0,0


for i in range(2,n+1):
    if prime[i]:
        prime[i] = 0
        k-=1
        if k == 0:
            print(i)
            exit()

        for j in range(i*i,n+1,i):
            if prime[j]: 
                prime[j] = 0
                k-=1
            if k == 0:
                print(j)
                exit()

