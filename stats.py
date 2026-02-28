def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()


def get_num_words(filepath):
    file_contents = get_book_text("./books/frankenstein.txt")
    split = file_contents.split()
    return len(split)

def get_character_counts(filepath):
