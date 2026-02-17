r1=int(input())
c1=int(input())
A=[list(map(int,input().split())) for _ in range(r1)]

r2=int(input())
c2=int(input())
B=[list(map(int,input().split())) for _ in range(r2)]

C=[[0]*c2 for _ in range(r1)]

for i in range(r1):
    for j in range(c2):
        for k in range(c1):
            C[i][j]+=A[i][k]*B[k][j]

for row in C:
    print(*row)