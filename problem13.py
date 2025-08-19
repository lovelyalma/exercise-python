def istrcmp(word_1: str, word_2:str):
    if word_1.lower() == word_2.lower():
        return True
    return False

print(istrcmp("lovelIE", "Lovelie"))
    