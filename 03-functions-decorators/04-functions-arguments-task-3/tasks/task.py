from typing import Dict

def combine_dicts(*args:Dict[str, int]) -> Dict[str, int]:
    dict_1 = {}
    for item in args:
        for key,value in item.items():
            dict_1[key] = dict_1.get(key, 0) + value
    return dict_1
