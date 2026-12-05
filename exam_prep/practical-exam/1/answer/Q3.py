import re
from collections import Counter


def repeated_bigrams(text: str) -> list:
    words = re.sub(r"[.,!?]", "", text.lower()).split()
    bigrams = [f"{a} {b}" for a, b in zip(words, words[1:])]
    counts = Counter(bigrams)
    return list(dict.fromkeys(bg for bg in bigrams if counts[bg] > 1))


if __name__ == "__main__":
    sample = "Machine learning is fun! Machine learning helps build smart apps, and smart apps are useful."
    print(repeated_bigrams(sample))
