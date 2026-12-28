t=int(input())
for _ in range(t):
    string=[]
    for i in range(0,10):
        string.append(list(input()))
    points=0
    ring1,ring2,ring3,ring4,ring5=1,2,3,4,5
    for i in range(0,10):
        for j in range(0,10):
            if (i<10 and i>=0 and (j==0 or j==9)) or (j<10 and j>=0 and (i==0 or i==9)):
                if string[i][j]=='X':
                    points+=ring1
            elif (i<9 and i>=1 and (j==1 or j==8)) or (j<9 and j>=1 and (i==1 or i==8)):
                if string[i][j]=='X':
                    points+=ring2
            elif (i<8 and i>=2 and (j==2 or j==7)) or (j<8 and j>=2 and (i==2 or i==7)):
                if string[i][j]=='X':
                    points+=ring3
            elif (i<7 and i>=3 and (j==3 or j==6)) or (j<7 and j>=3 and (i==3 or i==6)):
                if string[i][j]=='X':
                    points+=ring4
            elif (i<6 and i>=4 and (j==4 or j==5)):
                if string[i][j]=='X':
                    points+=ring5
    print(points)

            
    
    
    