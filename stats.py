from typing import TypedDict

class CharacterCount(TypedDict):
    char: str
    num: int

def book_string(book):
    with open(book) as f:
        contents = f.read()
        split = contents.split()
        return contents

def lower_count(text):
    alpha_count = {}
    for char in text.lower():
        if char in alpha_count:
            alpha_count[char] += 1
        else:
            alpha_count[char] = 1
    return alpha_count

def sort_help(dict):
    return dict["num"]

def sort_func(dict):
    result = []
    for key in dict:
        result.append({"char": key, "num": dict[key]})
    result.sort(reverse=True, key=sort_help)
    return result