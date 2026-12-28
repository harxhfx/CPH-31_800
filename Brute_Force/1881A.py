t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    x = input()
    s = input()
    ans = -1
    for i in range(6):  # n*m <= 25, so 5 doublings reach len >= 32
        if s in x:
            ans = i
            break
        x += x
    print(ans)
