def solution(strArr):
    groups = {}
    for str in strArr:
        group = len(str)
        groups[group] = groups.get(group, 0) + 1
    return max(groups.values())