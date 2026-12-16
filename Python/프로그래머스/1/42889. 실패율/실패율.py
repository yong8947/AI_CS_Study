def solution(n, stages):
    failure = {}
    total_user = len(stages)
    
    # 실패율 구하기
    for i in range(1,n+1):
        fail_user = stages.count(i)
        
        if fail_user == 0:
            failure[i] = 0
        else:
            failure[i] = fail_user / total_user
            total_user -= fail_user
   
    # 실패율이 높은 순으로 정렬
    ans = sorted(failure, key=lambda x: failure[x], reverse=True)
    return ans

"""
# 시간복잡도 개선 및 동일 실패율을 가질 때 스테이지 번호가 작은 순서로 정렬 명시

def solution(n, stages):
    counts = [0] * (n + 2)
    for s in stages:
        counts[s] += 1

    total_user = len(stages)
    failure = {}

    for i in range(1, n + 1):
        if total_user == 0:
            failure[i] = 0
        else:
            failure[i] = counts[i] / total_user
            total_user -= counts[i]

    return sorted(failure, key=lambda x: (-failure[x], x))
"""