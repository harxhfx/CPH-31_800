t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    b=[]
    index=[]
    for x in a:
        b.append((n+1)-x)
    print(*(b))