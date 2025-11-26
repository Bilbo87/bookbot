def count_words(text):
        return len(text.split())

def count_unique_letters(text):
        lowered_text = text.lower()
        letters_list = list(lowered_text)
        unique_letter_counts = dict()
        for letter in letters_list:
            if letter in unique_letter_counts:
                unique_letter_counts[letter] += 1
            else:
                unique_letter_counts[letter] = 1
                  
        return unique_letter_counts
        

