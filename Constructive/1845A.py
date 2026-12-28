t=int(input())
for _ in range(0,t):
    n,k,x=map(int,input().split())
    if x!=1:
        print("YES")
        print(n)
        print(*([1]*n))
    ## x==1
    elif k==1:
        print("NO")
    elif n%2==0:
        print("YES")
        print(n//2)
        print(*([2]*(n//2)))
    elif k>=3:
            print("YES")
            print(n//2)
            print(3,*([2]*(n//2 -1)))
    else:
        print("NO")
