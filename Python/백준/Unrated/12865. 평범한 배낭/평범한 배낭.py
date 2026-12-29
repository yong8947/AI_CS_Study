N, K = map(int, input().split())
arr = []
for i in range(N):
    W, V = map(int, input().split())
    arr.append((W, V))

dp = [0] * (K + 1)

for w, v in arr:
    for j in range(K, w - 1, -1):
        dp[j] = max(dp[j], dp[j - w] + v)

print(dp[K])