import sys
import re
from collections import Counter

def word_frequency(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return Counter(words)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python word_frequency.py <file_path>")
        sys.exit(1)
    try:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            content = f.read()
        frequencies = word_frequency(content)
        for word, count in frequencies.most_common():
            print(f"{word}: {count}")
    except FileNotFoundError:
        print("File not found")
