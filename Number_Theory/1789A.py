import math

t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    found = False
    for i in range(n):
        for j in range(i+1,n):
            if math.gcd(a[i],a[j])<=2:
                found=True
                break
        if found:
            break
    if found:
        print("Yes")
    else:
        print("No")