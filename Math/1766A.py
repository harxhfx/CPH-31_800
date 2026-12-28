t=int(input())
# for _ in range(t):
#     n=input()
#     count=0
#     for num in range(1,int(n)+1):
#         number=list(map(int,str(num)))
#         if sum(number)==number[0]:
#             count+=1
#     print(count)

for _ in range(t):
    n=input()
    print(9*(len(n)-1)+int(n[0]))