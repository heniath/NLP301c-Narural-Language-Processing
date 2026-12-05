import re
from collections import Counter

def count_words(test: str) -> dict:
    clean = re.sub(r'[.,!?]', '', test.lower().strip())
    words = [w for w in clean.split() if len(w) >= 3]
    return dict(sorted(Counter(words).items()))

if __name__ == '__main__':
    print(count_words('This laptop is fast! Is it worth it? Yes, this laptop is very fast.'))