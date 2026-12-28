t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    ans=0
    x=0
    if n%2==0:
        for num in a:
            ans = ans^num
        if ans==0:
            print(0)
        else:
            print(-1)
    else:
        for num in a:
            ans = ans^num
        if ans>=0 and ans<256:
                print(ans)
        else:
            print(-1)

