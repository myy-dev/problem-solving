def solution(my_string, indices):
    ans = ""
    for i, v in enumerate(my_string):
        if i not in indices:
            ans += v
    return ans
