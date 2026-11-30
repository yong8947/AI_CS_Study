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