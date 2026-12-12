def solution(a, b):
    """
    1. a-1월까지를 일 수로 변환 후 b를 더해 총 일수를 저장한다.
    2. (총 일수) % 7을 하여 1월 1일은 금요일이므로 0 = 금, 1 = 토 .... 로 생각
    
    """
    day = ['THU','FRI','SAT','SUN','MON','TUE','WED']
    days_in_month = {1:31, 2:29, 3:31, 4:30, 5:31, 6:30, 7:31, 8:31, 9:30, 10:31, 11:30, 12:31}
    total_days = b
    
    for i in range(1,a):
        total_days += days_in_month[i]
        
    return day[total_days % 7]