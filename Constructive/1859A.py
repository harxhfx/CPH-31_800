import sys
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,sys.stdin.readline().split()))
    b=[]
    c=[]
    if len(set(a))==1:
        print(-1)
    else:
        mx=max(a)
        while mx in a:
            c.append(mx)
            a.remove(mx)
        b=a
        print(len(b),len(c))
        print(*b)
        print(*c)

