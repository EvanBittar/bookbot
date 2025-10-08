def count_words(text):
    words = text.split()
    return len(words)

def count_characters(text):
    text = text.lower()
    char_count = {}
    for char in text:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

def sort_on(char):
    return char["num"]

def char_digit_to_sort(text):
    char_count = count_characters(text)
    char_list = []
    for char, num in char_count.items():
        # skip common whitespace by default
        if char in (' ', '\t', '\n'):
            continue
        char_list.append({"char": char, "num": num})
    char_list.sort(key=sort_on, reverse=True)
    return char_list