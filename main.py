from stats import get_num_words, get_character_count, sort_dict
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)


def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents

def main():
    path = sys.argv[1]
    book_text = get_book_text(path)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {get_num_words(book_text.split())} total words")
    print("--------- Character Count -------")
    char_count = get_character_count(str(book_text))
    sorted_char_count = sort_dict(char_count)
    for i in sorted_char_count:
        print(f"{i["char"]}: {i["num"]}")
    print("============= END ===============")
main()