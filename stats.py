# stats.py

def get_num_words(text: str) -> int:
    return len(text.split())

def get_char_counts(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for ch in text.lower():
        counts[ch] = counts.get(ch, 0) + 1
    return counts

def sort_char_counts(char_counts: dict[str, int]) -> list[dict[str, int]]:
    items: list[dict[str, int]] = []
    for ch, num in char_counts.items():
        if ch.isalpha():  # only letters
            items.append({"char": ch, "num": num})
    def sort_on(d):      # helper for .sort()
        return d["num"]
    items.sort(key=sort_on, reverse=True)
    return items
