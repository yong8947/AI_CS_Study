def solution(d, budget):
    cnt = 0
    for m in sorted(d):
        if m <= budget:
            cnt += 1    
            budget -= m
    return cnt