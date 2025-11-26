from stats import count_words, count_unique_letters, sort_unique_letters_by_count
import sys

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents

def main():
    if len(sys.argv)!=2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    bookpath = sys.argv[1]
    text = get_book_text(bookpath)
    #print(text)
    #print(f"Found {count_words(text)} total words")
    #print(count_unique_letters(text))
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {bookpath}...")
    print("----------- Word Count ----------")
    print(f"Found {count_words(text)} total words")
    print("--------- Character Count -------")
    sorted_chars = sort_unique_letters_by_count(count_unique_letters(text))

    for item in sorted_chars:
        ch = item["char"]
        co = item["num"]
        if ch.isalpha():
            print(f"{ch}: {co}")
    print("============= END ===============")
main()