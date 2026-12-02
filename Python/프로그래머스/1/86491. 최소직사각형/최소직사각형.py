def solution(sizes):
    sizes.sort()
    row,col = 0,0
    
    for a,b in sizes:
        if a<b: a,b = b,a
        if a > row : row = a
        if b > col : col = b
        
    return row * col