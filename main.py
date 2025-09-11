import sys

from stats import (
    count_words,
    count_characters,
    character_sort,
)

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    counted_words = count_words(text)
    counted_letters_dict = count_characters(text)
    sorted_character_list = character_sort(counted_letters_dict)
    print_report(book_path, counted_words, sorted_character_list)

def print_report(book_path, counted_words, sorted_character_list):    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {counted_words} total words")
    print("--------- Character Count -------")
    for each_character in sorted_character_list:
        if not each_character["char"].isalpha():
            continue
        print(f"{each_character["char"]}: {each_character["nums"]}")
    print("============= END ===============")


main()