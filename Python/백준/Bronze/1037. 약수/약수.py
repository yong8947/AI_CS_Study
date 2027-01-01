# 약수의 개수
n = int(input())
# 진짜 약수
measures = list(map(int, input().split()))

# 최솟값과 최댓값을 곱한 값이 곧 구하는 값
print(max(measures) * min(measures))