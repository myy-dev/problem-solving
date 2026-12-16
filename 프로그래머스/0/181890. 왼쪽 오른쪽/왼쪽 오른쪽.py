def solution(str_list):
    chars = ["l", "r"]
    for i, v in enumerate(str_list):
        if v in chars:
            if v == "l":
                return str_list[0:i] if i - 1 >= 0 else []
            return str_list[i + 1 :] if i + 1 < len(str_list) else []
    return []
