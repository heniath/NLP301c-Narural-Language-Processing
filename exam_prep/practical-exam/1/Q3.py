import re
from collections import Counter

def repeated_bigrams(text):
    processed = re.sub(r'[.,!?]', '', text.lower()).split()
    bigrams = [f'{a} {b}' for a, b in zip(processed, processed[1:])]
    counter = Counter(bigrams)
    return list(dict.fromkeys(bigram for bigram in bigrams if counter[bigram] > 1))

if __name__ == "__main__":
    sample = "Machine learning is fun! Machine learning helps build smart apps, and smart apps are useful."
    print(repeated_bigrams(sample))
