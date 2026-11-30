def solution(arr, flag):
    res = []
    for i, v in enumerate(flag):
        if v:
            for _ in range(arr[i] * 2):
                res.append(arr[i])
        else:
            for _ in range(arr[i]):
                res.pop()
    return res
