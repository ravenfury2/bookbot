def count_words(input_book):
    #word_splitting = input_book.split() #commented out, but kept in case. Optimized into return
    return len(input_book.split())

def count_characters(input_book):
    lowered_case_words = input_book.lower()
    split_words = lowered_case_words.split()
    character_dictionary = {}
    letter_count = 1
    for word in split_words:
        for letter in word:
            if letter in character_dictionary:
                character_dictionary[letter] += letter_count
            else:
                character_dictionary[letter] = letter_count
    return character_dictionary
