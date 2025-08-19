from collections import defaultdict

def anagrams(words):
    groups = defaultdict(list)
    for word in words:
        key = "".join(sorted(word))
        groups[key].append(word)
    return list(groups.values())


print(anagrams(['eat','ate','done','tea','soup','node']))
