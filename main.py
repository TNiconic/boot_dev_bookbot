from stats import book_string
from stats import lower_count
from stats import sort_func
import sys

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

book = sys.argv[1]
text = book_string(book)
num_words = len(text.split())
chars = lower_count(text)
sorting = sort_func(chars)

print("============ BOOKBOT ============")
print(f"Analyzing book found at {book}...")
print("----------- Word Count ----------")
print(f"Found {num_words} total words")
print("--------- Character Count -------")
for alpha in sorting:
    if alpha["char"].isalpha():
        print(f"{alpha['char']}: {alpha['num']}")
    else:
        continue
print("============= END ===============")