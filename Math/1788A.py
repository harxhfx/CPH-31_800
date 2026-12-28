t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    found=False    
    for k in range(0,n-1):
        if a[0:k+1].count(2)==a[k+1:n].count(2):
            print(k+1)
            found=True
            break
    if found==False:
        print(-1)
            