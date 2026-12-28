def check_sorted(array):
    i=0
    sorted=True
    while i+1<n:
        if not(array[i]<array[i+1]):
            sorted=False
            break
        i+=1
    return sorted


t = int(input())
for _ in range(t):
    n = int(input())
    if not(n>=3 and n<=10):
        continue
    a = list(map(int,input().split()))
    if not(len(a)==n):
        continue
    found=False
    for i in a:
        if a.count(i)>1 or (i<1 or i>n):
            print("NO")
            found=True
            break
    if found==True:
        continue
    if check_sorted(a)==True:
        print("YES")
        continue
    i=1
    can_be_sorted=False
    while i<n-1:
        if a[i-1]<a[i] and a[i]>a[i+1]:
            c = a[i+1]
            a[i+1] = a[i]
            a[i] = c
            if check_sorted(a)==True:
                can_be_sorted=True
                break
            else:
                i=1
        else:
            i+=1
    if can_be_sorted==True:
        print("YES")
    else:
        print("NO")