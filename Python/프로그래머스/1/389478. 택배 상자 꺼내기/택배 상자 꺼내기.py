def solution(n, w, num):
    arr = []
    i = 1
    while i <= n:
        l = []
        for j in range(i,i+w):
            if j > n:
                l.append(0)
            else:
                l.append(j)
        arr.append(l)
        i += w
        
    for k in range(len(arr)):
        if k%2:
            arr[k] = arr[k][::-1]
                      
    cnt = 0
    a,b = 0, 0 # 타깃 인덱스 저장
    for j in range(len(arr)):
        if num in arr[j]:
            a = j
            b = arr[j].index(num)
        
    for j in range(len(arr)):
        if j >= a and arr[j][b] != 0:
            cnt += 1
            
    return cnt


"""
# 생각만 하고 코드로 구현하지 못한 풀이 (다른 사람이 풀어놨길래 ㅎㅎ)
def solution(n, w, num):
    m1 = num%(w*2)
    m2 = ((w*2+1) - m1)%(w*2)
    # num 이상 n 이하의 수들 중 2*w로 나눈 나머지가 m1,m2인 것들의 수를 세면 된다.
    return len(range(num,n+1,w*2)) + len(range(num + (m2-m1)%(w*2), n+1, w*2))
    
    
# Gemini피셜 이상적인 코드
def solution(n, w, num):
    idx = num - 1
    target_row = idx // w
    # 짝수 층: 왼쪽 -> 오른쪽(idx % w), 홀수 층: 오른쪽 -> 왼쪽(w - 1 - idx % w)
    target_col = (idx % w) if target_row % 2 == 0 else (w - 1 - idx % w)

    total_rows = (n - 1) // w + 1
    count = 1  # num 자기 자신 포함

    # target_row 바로 위층부터 맨 위층까지만 확인
    for r in range(target_row + 1, total_rows):
        pos_in_row = target_col if r % 2 == 0 else (w - 1 - target_col)
        box_num = r * w + pos_in_row + 1
        if box_num <= n:
            count += 1

    return count
    
"""
