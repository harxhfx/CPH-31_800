t=int(input())
for _ in range(t):
    a,b,c=map(int,input().split())
    if a==b and a==c and not(a%2==0):
        print("First")
    elif a==b and a==c and (a%2==0):
        print("Second")
    elif (a>=b+c):
        print("First")
    elif (b>=a+c):
        print("Second")
    elif (a+c>b+c):
        print("First")
    elif (a+c<b+c):
        print("Second")
    elif a==b and c%2==0:
        print("Second")
    elif a==b and c%2!=0:
        print("First")        