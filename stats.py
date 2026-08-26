def count_words(book_text: str) -> int:
     return len(book_text.split())

def get_char_count(book_text: str) -> dict[str, int]:
    char_counts: dict[str, int] = {}
    for char in book_text:
       lower_char = char.lower()
       char_counts[lower_char] = char_counts.get(lower_char, 0) +1
    return char_counts

def sort_on(item: tuple[str, int]) -> int:
    return item[1]

def chars_dict_to_sorted_list(char_dict: dict[str, int]) -> list[tuple[str, int]]:
    char_list: list[tuple[str, int]] =  []
    for char, count in char_dict.items():
        char_list.append((char, count))

    sorted_list = sorted(char_list, key=sort_on, reverse=True)
    return sorted_list
