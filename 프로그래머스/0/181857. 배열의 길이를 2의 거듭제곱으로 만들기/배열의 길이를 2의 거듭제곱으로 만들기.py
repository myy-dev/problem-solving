def solution(arr):
    arr_len = len(arr)
    min_len = 1
    while True:
        if min_len >= arr_len:
            break
        min_len *= 2
    return arr + [0] * (min_len - arr_len)