# Домашнее задание 7
# принимает список слов и группирует их по длине

from collections import defaultdict

def group_worlds_by_length(words: list) -> defaultdict:
    if not isinstance(words, list):
        raise TypeError("Слова должны быть в виде списка")
    grouped = defaultdict(list)
    for word in words:
        grouped[len(word)].append(word)
    return grouped

words1 = [
    "код",
    "питон",
    "список",
    "словарь",
    "экран",
    "данные"

]

print(group_worlds_by_length(words1))

