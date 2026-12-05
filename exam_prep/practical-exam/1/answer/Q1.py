import re
from collections import Counter


def count_words(text: str) -> dict:
    clean = re.sub(r"[.,!?]", "", text.lower())
    words = [w for w in clean.split() if len(w) >= 3]
    return dict(sorted(Counter(words).items()))


if __name__ == "__main__":
    sample = "This laptop is fast! Is it worth it? Yes, this laptop is very fast."
    print(count_words(sample))
