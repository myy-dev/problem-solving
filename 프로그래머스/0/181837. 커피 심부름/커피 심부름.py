def solution(order):
    l_cnt = 0
    for o in order:
        if "cafelatte" in o:
            l_cnt += 1
    return l_cnt * 5000 + (len(order) - l_cnt) * 4500