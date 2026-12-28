t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    op=0
    a.sort()
    while sum(a)<0:
        a[0]=1
        op+=1
        a.sort()
    ## count of +1 and -1 is equal
    if a.count(-1)%2==0:
        print(op)
    else:
        print(op+1)

