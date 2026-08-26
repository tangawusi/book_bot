import sys

from stats import chars_dict_to_sorted_list, count_words, get_char_count


def get_book_text(file_path: str) -> str:
    with open(file_path, encoding='utf-8') as f:
        return f.read()

def print_report(file_path: str, word_count: int, sorted_chars: list[tuple[str, int]]) -> None:
        #Header
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {file_path}...")
        print("----------- Word Count ----------")
        print(f"Found {word_count} total words")
        print("--------- Character Count -------")

        # Character count section – only alphabetic characters
        for char, count in sorted_chars:
            if char.isalpha():
                print(f"{char}: {count}")

        # Footer
        print("============= END ===============")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_path: str=  sys.argv[1]

    book_text: str = get_book_text(file_path)

    word_count: int = count_words(book_text)


    char_counts: dict[str, int] = get_char_count(book_text)

    sorted_chars: list[tuple[str, int]] = chars_dict_to_sorted_list(char_counts)

    print_report(file_path, word_count, sorted_chars)


if __name__ == "__main__":
    main()
