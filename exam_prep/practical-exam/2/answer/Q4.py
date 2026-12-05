import re
from collections import Counter


def is_spam(text: str) -> bool:
    if re.search(r"\$[A-Za-z]+\b", text):
        return True

    words = re.sub(r"[.,!?]", "", text.lower()).split()
    if not words:
        return False

    counts = Counter(words)
    if any(c > 3 for c in counts.values()):
        return True

    if len(words) >= 5 and len(counts) / len(words) < 0.5:
        return True

    return False


if __name__ == "__main__":
    samples = [
        "Buy now! Buy now! Buy now! Buy now!",
        "Win a prize today with $CASH bonus.",
        "The exam costs $50 and starts on Monday morning.",
        "Yes, yes!",
    ]
    for s in samples:
        print(is_spam(s))
