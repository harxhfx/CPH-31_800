t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    a.sort()
    if a[0]==a[n-1]:
        print("NO")
    else:
        ans=[max(a),min(a)]
        for i in range(1,n-1):
            ans.append(a[i])
        print("YES")
        print(*ans)

        