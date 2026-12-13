def order_words(text):
    if not text:
        return ""

    def find_digit(word):
        for ch in word:
            if ch.isdigit():
                return int(ch)
        return 0

    words = text.split()
    words.sort(key=find_digit)
    return " ".join(words)
