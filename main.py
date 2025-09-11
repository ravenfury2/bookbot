from stats import count_words
from stats import count_characters

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    printed_book = get_book_text("./books/frankenstein.txt")
    counted_words = count_words(printed_book)
    counted_letters = count_characters(printed_book)
    print(f"{counted_words} words found in the document")
    print(counted_letters)


main()