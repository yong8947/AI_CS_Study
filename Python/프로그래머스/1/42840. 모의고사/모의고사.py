def solution(answers):
    n1 = [1, 2, 3, 4, 5]
    n2 = [2, 1, 2, 3, 2, 4, 2, 5]
    n3 = [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]
    count_correct = {1:0,2:0,3:0}
    
    for i in range(len(answers)):
        if n1[i%len(n1)] == answers[i]:
            count_correct[1] += 1
        if n2[i%len(n2)] == answers[i]:
            count_correct[2] += 1
        if n3[i%len(n3)] == answers[i]:
            count_correct[3] += 1
            
    max_score = max(count_correct.values())
    return sorted(k for k,v in count_correct.items() if v == max_score)