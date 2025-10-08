from stats import count_words , char_digit_to_sort
import sys

def get_book_text(path):
    with open(path) as file:
        return file.read()
def main():
    if len(sys.argv) == 1:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    text = get_book_text(f"/home/evan/bookbot/{sys.argv[1]}")
    nums_words = count_words(text)
    char_sort = char_digit_to_sort(text)
    print_report(nums_words, char_sort,sys.argv[1])

def print_report(nums_words, char_sort,name):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {name}...")
    print("----------- Word Count ----------")
    print(f"Found {nums_words} total words")
    print("--------- Character Count -------")
    for i in char_sort:
        if not i["char"].isalpha():
            continue
        print(f"{i['char']}: {i['num']}")

main()
# print(len(sys.argv))