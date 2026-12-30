N = int(input())
A = list(map(int, input().split()))
I = sorted((v, i) for i, v in enumerate(A))
P = [0] * N

for r, (_, i) in enumerate(I):
    P[i] = r

print(*P)