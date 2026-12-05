import re
from collections import Counter

def count_words(a: str) -> dict:
    clean = re.sub(r'[.,!?]', '', a.lower())
    words = [w for w in clean.split() if len(w) >= 3]
    counts = Counter(words)
    sorted_by_value = dict(
      sorted(counts.items(), key=lambda item: item[1], reverse=True)
    )
    return sorted_by_value
    #return dict(sorted(Counter(words).items()))

if __name__ == '__main__':
    print(count_words('This laptop is fast! Is it worth it? Yes, this laptop is very fast.'))