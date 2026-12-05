def solution(myString, pat):
    ans = 0
    for i, v in enumerate(myString):
        if v == pat[0]:
            if myString[i : i + len(pat)] == pat:
                ans += 1
    return ans
