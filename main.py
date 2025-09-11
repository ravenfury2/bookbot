from stats import count_words

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

'''def count_words(input_book):
    #word_splitting = input_book.split() #commented out, but kept in case. Optimized into return
    return len(input_book.split())'''




def main():
    printed_book = get_book_text("./books/frankenstein.txt")
    counted_words = count_words(printed_book)
    print(f"{counted_words} words found in the document")


main()