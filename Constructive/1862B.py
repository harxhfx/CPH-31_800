import random
t=int(input())
for _ in range(t):
    n=int(input()) #length of sequence b
    b=list(map(int,input().split()))
    a=[]
    a.append(b[0])
    for i in range(1,n):
        if b[i]>=b[i-1]:
            a.append(b[i])
        else:
            a.append(b[i])
            a.append(b[i])
    print(len(a))
    print(*a)
                

