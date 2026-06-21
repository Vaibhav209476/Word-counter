import string
from collections import Counter

def clean_text(text):
    # Remove punctuation and convert to lowercase
    translator = str.maketrans('', '', string.punctuation)
    return text.translate(translator).lower()

def get_words(text):
    cleaned = clean_text(text)
    return cleaned.split()

def word_count(words):
    return len(words)

def word_frequency(words):
    return Counter(words)

def top_n_words(counter, n=10):
    return counter.most_common(n)

def read_from_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return file.read()

def main():
    print("==== WORD COUNTER TOOL ====")
    print("1. Enter text manually")
    print("2. Read from file")

    choice = input("Choose option (1/2): ")

    if choice == "1":
        text = input("\nEnter your text:\n")
    elif choice == "2":
        filename = input("Enter file name (with path if needed): ")
        try:
            text = read_from_file(filename)
        except FileNotFoundError:
            print("File not found!")
            return
    else:
        print("Invalid choice")
        return

    words = get_words(text)

    total_words = word_count(words)
    freq = word_frequency(words)

    print("\n==== RESULTS ====")
    print("Total words:", total_words)
    print("Unique words:", len(freq))

    print("\nTop 10 most common words:")
    for word, count in top_n_words(freq, 10):
        print(f"{word}: {count}")

    # Extra stats
    if words:
        avg_word_length = sum(len(w) for w in words) / len(words)
        print("\nAverage word length:", round(avg_word_length, 2))

if __name__ == "__main__":
    main()
