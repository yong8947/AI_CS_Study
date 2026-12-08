import math

def is_prime(num):
    for i in range(2, math.isqrt(num)+1):
        if num % i == 0:
            return False
    return True

def solution(n):
    ans = [num for num in range(2,n+1) if is_prime(num)]
    return len(ans)