t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    min_diff=a[1]-a[0]
    for i in range(0,len(a)-1):
        diff = a[i+1]-a[i]
        if diff<min_diff:
            min_diff=diff
    if min_diff<0:
        print(0)
    else:
        print(min_diff // 2 +1)

