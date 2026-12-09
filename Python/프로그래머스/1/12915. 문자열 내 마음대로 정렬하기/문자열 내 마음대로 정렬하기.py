def solution(strings, n):
    strings.sort(key=lambda x: (x[n], x)) 
    # n번 인덱스를 기준으로 정렬 / 같을 경우 사전순 정렬
    return strings