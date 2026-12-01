def solution(a, b, n):
    ans = 0
    while n >= a:
        get_cola = n//a * b # 빈 병으로 얻는 콜라 저장
        ans += get_cola 
        n = n%a # 콜라로 바꿔먹고 남은 빈 병
        n += get_cola # 받은 콜라 마시고 생긴 빈 병
        
    return ans