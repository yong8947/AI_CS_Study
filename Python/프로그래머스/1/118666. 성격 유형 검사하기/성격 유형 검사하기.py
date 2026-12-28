# 내가 푼 코드
def solution(survey, choices):
    survey_point = {'R':0,'T':0,'C':0,'F':0,'J':0,'M':0,'A':0,'N':0}
    get_point = [0,3,2,1,0,1,2,3]
    
    for i in range(len(choices)):
        n = survey[i]
        # choices[i] == 4인 경우는 어차리 +0 이므로 따로 처리x
        if choices[i] < 4:
            survey_point[n[0]] += get_point[choices[i]]
        else:
            survey_point[n[1]] += get_point[choices[i]]
    
    # 튜플을 알파벳순으로 정렬하여 동점 시 알파벳순 처리
    final_check = [('R','T'),('C','F'),('J','M'),('A','N')]
    ans = ""
    
    for i,j in final_check:
        if survey_point[i] >= survey_point[j]:
            ans += i
        else:
            ans += j
    
    return ans


"""
# 제미나이 피셜 이상적인 코드 

def solution(survey, choices):
    scores = {'R': 0, 'T': 0, 'C': 0, 'F': 0, 'J': 0, 'M': 0, 'A': 0, 'N': 0}

    for types, choice in zip(survey, choices):
        if choice < 4:
            scores[types[0]] += 4 - choice
        elif choice > 4:
            scores[types[1]] += choice - 4

    indicators = [('R', 'T'), ('C', 'F'), ('J', 'M'), ('A', 'N')]
    return "".join(a if scores[a] >= scores[b] else b for a, b in indicators)

"""