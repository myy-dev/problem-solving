def solution(myString, pat):
    candi = []
    for i in range(len(myString) - 1):
        for j in range(i + 1, len(myString) + 1):
            sub = myString[i:j]
            if sub.endswith(pat):
                candi.append(myString[i:j])
    return sorted(candi, key=lambda x: len(x))[-1]
