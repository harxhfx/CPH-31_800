t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    found=False
    for j in a:
        if j == k:
            found=True
            break
    if found==True:
        print("YES")
    else:
        print("NO")
    

    