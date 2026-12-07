def solution(s):
    s = s.replace(' ', '0')
    arr = []
    j = 0
    
    for i in s:
        if i == '0':
            arr.append(' ')
            j = 0
            continue
        
        if j % 2 == 0:
            arr.append(i.upper()) 
            j += 1
        else:
            arr.append(i.lower())
            j += 1
    
    return "".join(arr)