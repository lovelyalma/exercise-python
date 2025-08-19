from collections import Counter

def char_frequency(filename):
    with open(filename, encoding="utf-8") as f:
        text = f.read()
    freq = Counter(text)
    return freq

def guess_file_type(filename):
    freq = char_frequency(filename)
    text = "".join(freq.keys())
    if "def" in text or "import" in text:
        return "Python file"
    elif ";" in text or "{" in text:
        return "C file"
    else:
        return "Text file"


print(guess_file_type("example.py"))
