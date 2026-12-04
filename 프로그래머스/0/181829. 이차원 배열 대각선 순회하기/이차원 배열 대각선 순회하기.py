def solution(board, k):
    ans = 0
    for i, r in enumerate(board):
        for j, v in enumerate(r):
            if i + j <= k:
                ans += v
    return ans
