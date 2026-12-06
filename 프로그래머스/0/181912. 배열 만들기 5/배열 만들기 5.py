def solution(intStrs, k, s, l):
    ans = []
    for string in intStrs:
        cut = int(string[s : s + l])
        if cut > k:
            ans.append(cut)
    return ans
