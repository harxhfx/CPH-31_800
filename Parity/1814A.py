t=int(input())
for _ in range(t):
    n,k=map(int,input().split())

    if k==1:
        print("YES")
    elif n%2==0:
        print("YES")
    else: ## n is odd
        if k%2==0: ## k is even
            print("NO")
        else: ##k is odd n-k is even
            print("YES")
