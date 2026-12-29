import sys
import heapq

input = sys.stdin.readline

N = int(input())

ans = []
left = []   # 최대 힙
right = []  # 최소 힙

for _ in range(N):
    num = int(input())

    if len(left) == len(right):
        heapq.heappush(left, -num)
    else:
        heapq.heappush(right, num)

    if right and -left[0] > right[0]:
        a = -heapq.heappop(left)
        b = heapq.heappop(right)

        heapq.heappush(left, -b)
        heapq.heappush(right, a)

    ans.append(-left[0])

for a in ans:
    print(a)