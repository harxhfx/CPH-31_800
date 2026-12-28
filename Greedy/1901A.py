t=int(input()) #no of test cases
while t>0:
    n,x=map(int,input().split()) # n- no of gas stations x- a point on number line
    a=list(map(int,input().split()))
    p=0
    q=1
    sorted=True
    while q<n:
        if not(a[p]<=a[q]):
            sorted=False
            break
        p+=1
        q+=1
    if sorted==False:
        exit()
    max_distance=0
    last_distance=2*(x-a[n-1])
    initial_distance=a[0]-0
    A=0
    B=1
    while B<n:
        distance=a[B]-a[A]
        if distance>=max_distance:
            max_distance=distance
        B+=1
        A+=1
    min_tank=0
    if max_distance>=last_distance and max_distance>=initial_distance:
        min_tank=max_distance*1
    elif max_distance>=last_distance and max_distance<=initial_distance:
        min_tank=initial_distance*1
    else:
        if last_distance>initial_distance:
            min_tank=last_distance*1
        else:
            min_tank=initial_distance*1
    print(min_tank)
    t-=1