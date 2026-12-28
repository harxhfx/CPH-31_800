t=int(input()) # test cases
for _ in range(t):
    n= int(input())
    s= input()
    if '...' in s:
        print(2)
    else:
        print(s.count("."))
