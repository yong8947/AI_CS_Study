def solution(s, n):
    A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    a = "abcdefghijklmnopqrstuvwxyz"
    ans = ""
    
    for i in range(len(s)):
        if s[i].isupper():
            k = A.index(s[i])
            ans += A[(k+n)%26]
        elif s[i].islower():
            k = a.index(s[i])
            ans += a[(k+n)%26]
        elif s[i] == ' ':
            ans += ' '
            
    return ans