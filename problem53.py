from collections import Counter

def word_frequency(words):
    counter = Counter(words)
    return sorted(counter.items(), key=lambda x: x[1], reverse=True)


text = "the cat and the dog and the dog"
words = text.split()
print(word_frequency(words))
