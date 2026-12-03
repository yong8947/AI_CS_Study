def solution(s):
    dic_num = {
        "zero" : "0",
	    "one" : "1",
	    "two" : "2",
	    "three" : "3",
	    "four" :  "4",
	    "five" : "5",
	    "six" : "6",
	    "seven" : "7",
	    "eight" : "8",
	    "nine" : "9"
    }
    arr = list(dic_num.keys())
    for i in range(10):
        if arr[i] in s:
            s = s.replace(arr[i], dic_num[arr[i]])
    
    return int(s)
    