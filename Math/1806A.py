t=int(input())
for _ in range(t):
    a,b,c,d=map(int,input().split())
    up=d-b
    left=a-b+d-c
    if left<0 or up<0:
        print(-1)
    else:
        print(left+up)