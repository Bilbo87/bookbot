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
def sort_on(items):
      return items["num"]
        
def sort_unique_letters_by_count(unique_letter_counts):
      sorted_letter_counts = []
      for letter in unique_letter_counts:
            count = unique_letter_counts[letter]
            sorted_letter_counts.append({"char": letter, "num": count})
    
      sorted_letter_counts.sort(reverse=True, key=sort_on)               
      return sorted_letter_counts
