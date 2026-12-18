def solution(my_string):
    ans = [0] * 52
    for c in my_string:
        if c.isupper():
            ans[ord(c) - 65] += 1
        else:
            ans[ord(c) - 71] += 1
    return ans
