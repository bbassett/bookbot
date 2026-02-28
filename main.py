from stats import get_num_words


def main():
    count = get_num_words("./books/frankenstein.txt")
    print(f"Found {count} total words")


main()
