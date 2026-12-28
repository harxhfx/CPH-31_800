def check_unique(array):
    b= set(array)
    return len(b)

t= int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    tuple_a=tuple(set(a))
    is_good=False
    if n%2==0:
        if check_unique(a)==1:
            is_good=True
        elif check_unique(a)==2:
            if a.count(tuple_a[0])==a.count(tuple_a[1]):
                is_good=True
            else:
                is_good=False
        else:
            is_good=False
    else:
        if check_unique(a)==1:
            is_good=True
        elif check_unique(a)==2:
            if a.count(tuple_a[0])>a.count(tuple_a[1]):
                if a.count(tuple_a[0])==a.count(tuple_a[1])+1:
                    is_good=True
                else:
                    is_good=False
            elif a.count(tuple_a[0])<a.count(tuple_a[1]):
                if a.count(tuple_a[0])+1==a.count(tuple_a[1]):
                    is_good=True
                else:
                    is_good=False
            else:
                is_good=False
        else:
            is_good=False
    if is_good==True:
        print("Yes")
    else:
        print("No")
    

