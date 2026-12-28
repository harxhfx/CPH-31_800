# t=int(input())
# for _ in range(t):
#     n=int(input())
#     a=list(map(int,input().split()))
#     i,op=0,0
#     while i<len(a)-1:
#         if (a[i]+a[i+1])%2==0:
#             a[i]=a[i]*a[i+1]
#             a.pop(i+1)
#             op+=1
#         else:
#             i+=1
#     print(op)

t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    i,op=0,0
    while i<len(a)-1:
        if (a[i]+a[i+1])%2==0:
            a.pop(i+1)
            op+=1
        else:
            i+=1
    print(op)
    