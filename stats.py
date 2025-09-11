def count_words(input_book):
    #word_splitting = input_book.split() #commented out, but kept in case. Optimized into return
    return len(input_book.split())

def count_characters(text):
    lowered_case_words = text.lower()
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

def sort_on(items):
    return items["nums"]

def character_sort(counted_letters):
    character_list = []
    for letters in counted_letters:
        '''character_nums_pair = {}             This entire block of
        nums = counted_letters[letters]         code can be condensed
        character_nums_pair["char"] = letters   down into the append's
        character_nums_pair["nums"] = nums      argument.'''
        
        character_list.append({"char": letters, "nums": counted_letters[letters]})
    character_list.sort(reverse=True, key=sort_on)
    return character_list

