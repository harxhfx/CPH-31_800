import sys
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,sys.stdin.readline().split()))
    odd=0
    even=0
    for i in a:
        if i%2==0:
            even+=1
        else:
            odd+=1
    if odd==0:
        print("YES")
    elif even==0:
        if odd%2==0:
            print("YES")
        else:
            print("NO")
    elif odd==1 and even==1:
        print("NO")
    elif odd%2==0:
        print("YES")
    else:
        print("NO")