t=int(input())
for _ in range(t):
    n=int(input())
    s=list(input())
    if len(s)>=2:
        while not(len(s)==0) and not(s[0]==s[len(s)-1]):
            s.pop(0)
            s.pop(len(s)-1)
        print(len(s))
    else:
        if len(s)==1:
            print(1)
        else:
            print(0)