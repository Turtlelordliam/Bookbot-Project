import sys
import stats


def get_book_text(path_to_file):
    with open(path_to_file) as fp:
        file_contents = fp.read()
    return file_contents



def bookbot(filepath):
    """ Prints a report of the word and alpha character count in the text
    located at `filepath`"""

    text = get_book_text(filepath)
    character_dict = stats.character_count(text)
    
    print(f"{'=' * 12} BOOKBOT {'=' * 12} ")
    print(f"Analyzing book found at {filepath}...")
    print(f"{'-' * 11} Word Count {'-' * 10}")
    print(f"Found {stats.num_of_words(text)} total words")
    print(f"{'-' * 9} Character Count {'-' * 7}")
    
    for character in stats.count_sorted(character_dict):
        if character["char"].isalpha():
            print(f"{character["char"]}: {character["num"]}")
    
    print(f"{'=' * 13} END {'=' * 15} ")
    return

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    bookbot(sys.argv[1])