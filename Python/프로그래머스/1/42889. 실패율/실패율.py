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