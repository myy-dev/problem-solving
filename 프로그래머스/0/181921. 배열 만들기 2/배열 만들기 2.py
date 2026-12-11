def solution(l, r):
    ans = []
    for n in range(l, r + 1):
        if set(str(n)) <= {"0", "5"}:
            ans.append(n)
    return ans if ans else [-1]