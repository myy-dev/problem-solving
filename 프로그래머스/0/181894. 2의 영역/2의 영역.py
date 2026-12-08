def solution(arr):
    indexs = [i for i, v in enumerate(arr) if v == 2]
    if not indexs:
        return [-1]
    return arr[indexs[0] : indexs[-1] + 1]
