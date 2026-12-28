t=int(input()) #no of test cases
if t<=0:
    exit()
while t>0:
    n,k=map(int,input().split()) #n- no of boxes k- length of subarray
    a=list(map(int,input().split()))
    #conditions on variables
    
    #checking_sorted
    sorted=True
    i=0
    j=1
    while j<n:
        if not(a[i]<=a[j]):
            sorted=False
            break
        i+=1
        j+=1
    #yes or no cases
    if k==1 and n>=1 and sorted==True:
        print("YES") 
    elif k==1 and n>1 and sorted==False:
        print("NO")
    elif k>=2:
        print("YES")
    t-=1