N=int(input())
A=list(map(int,input().split()))
op=0
if min(A)==0:
    print(0)
else:
    A= list(map(abs,A))
    op = min(A)
    print(op)
