# NLP301c Practical Exam (PE) Cheatsheet

> Based on past NLP301c PE papers (SU23–SP26). Recent exams (FA25–SP26) focus heavily on **Python string processing, regex (`re`), frequency counting (`Counter`), order-preserving deduplication, bigrams, and boolean checks** (4 questions: `2 + 2 + 3 + 3 = 10 marks`).

---

## 1. Built-in String Methods

| Method | What it does | Example |
|---|---|---|
| `s.lower()` / `s.upper()` | Lowercase / uppercase | `"Hello".lower()` → `"hello"` |
| `s.strip()` | Remove leading & trailing whitespace | `"  hi \n".strip()` → `"hi"` |
| `s.split()` | Split on any whitespace (collapses multiple spaces) | `"a   b\tc".split()` → `['a', 'b', 'c']` |
| `' '.join(lst)` | Join list of strings with `' '` | `' '.join(['a', 'b'])` → `"a b"` |
| `s.replace(a, b)` | Replace all `a` with `b` | `"hi!".replace("!", "")` → `"hi"` |
| `len(x)` | Length of string, list, set, or dict | `len("hello")` → `5` |

### Normalize messy spaces (1-liner)
```python
clean = " ".join(text.split())
# "  too   many   spaces  " -> "too many spaces"
```

### Character / word checks (return `True` / `False`)
* `w.isalpha()` — letters only (`"abc"` → `True`, `"ab1"` → `False`)
* `w.isdigit()` — digits only (`"123"` → `True`)
* `w.isalnum()` — letters and/or digits only, no punctuation (`"a1"` → `True`, `"a#1"` → `False`)
* `w.islower()` / `w.isupper()` — all lowercase / all uppercase letters
* `w.startswith("pre")` / `w.endswith("ing")`

---

## 2. Regular Expressions (`import re`)

Always use raw strings `r"..."` for regex patterns.

### The 3 core functions
```python
import re

# 1. Find all matches -> returns a list
re.findall(r"\d+", "Order 42 has 7 items")          # -> ['42', '7']

# Capturing group (...): re.findall returns ONLY what is inside (...)
re.findall(r"@([A-Za-z0-9]+)", "Hi @alice & @bob")  # -> ['alice', 'bob']

# 2. Replace matches
re.sub(r"[.,!?]", "", "Wait, really?!")             # -> "Wait really"
re.sub(r"\d+", "", "Error404 at 10:45")             # -> "Error at :"

# 3. Split by pattern (remember to filter empty strings!)
parts = [s.strip() for s in re.split(r"[.!?]+", "Hi! How are you? Fine.") if s.strip()]
# -> ['Hi', 'How are you', 'Fine']
```

### Essential regex symbols
| Symbol | Meaning | Example |
|---|---|---|
| `[a-z]`, `[A-Z]`, `[0-9]` | Single char in range | `[A-Za-z]` = any English letter |
| `[.,!?]` | Any single char from this set | Punctuation removal |
| `[^a-z]` | Any single char **NOT** in this set | `[^A-Za-z]` = non-letters |
| `\d` / `\w` / `\s` | Digit / letter-digit-`_` / whitespace | `\s+` = 1+ spaces |
| `+` / `*` / `?` | 1+ / 0+ / 0 or 1 times | `[a-z]+` = lowercase word |
| `{n}` / `{n,}` / `{n,m}` | Exact / at least / range count | `\d{3,}` = 3+ digits |
| `^` / `$` | Start / end of string | `^[a-z]` = starts with lowercase |
| `\b` | Word boundary | `\b[A-Z][a-z]+\b` = Capitalized word (skips `AI`) |
| `(.)\1+` | Backreference: same char repeated 2+ times | `re.sub(r"(.)\1+", r"\1", "heyyy")` → `"hey"` |

### Common exam regex snippets
```python
# Emails (must have @ and at least one . after @)
re.findall(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b", text)

# @usernames (strip @)
re.findall(r"@([A-Za-z0-9]+)", text)

# $Tags (letters only, keep $)
re.findall(r"\$[A-Za-z]+\b", text)

# Capitalized words (e.g. 'Apple', excludes all-caps 'AI')
re.findall(r"\b[A-Z][a-z]+\b", text)

# Multi-word Title Case phrases (2+ words, e.g. 'Data Scientist')
re.findall(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b", text)

# Collapse consecutive duplicate characters (case-sensitive)
re.sub(r"(.)\1+", r"\1", text)
```

---

## 3. Counting, Sorting & Max (`Counter`, `dict`, `sorted`, `max`)

```python
from collections import Counter

words = ["dog", "cat", "dog", "bird", "dog"]
counts = Counter(words)
# Counter({'dog': 3, 'cat': 1, 'bird': 1})
```

### Common operations
```python
# Dict sorted alphabetically by key
dict(sorted(counts.items()))
# -> {'bird': 1, 'cat': 1, 'dog': 3}

# Keys sorted by frequency (ascending)
sorted(counts, key=lambda w: counts[w])

# Keys sorted by frequency (descending)
sorted(counts, key=lambda w: counts[w], reverse=True)

# Check if any word repeats more than k times (e.g. spam detection)
any(c > 3 for c in counts.values())

# Compare two texts by word frequency (ignores word order)
Counter(words1) == Counter(words2)

# Longest word (tie-breaker: returns FIRST longest word)
max(words, key=len)
```

---

## 4. Deduplicating While Preserving Order

> **Trap:** Never use `list(set(words))` when the question says *"preserve order of first appearance"* — `set` scrambles order.

```python
# Option A: 1-liner (Python 3.7+ dicts preserve insertion order)
unique = list(dict.fromkeys(words))

# Option B: explicit seen-set loop (best when combining with extra conditions)
seen = set()
unique = []
for w in words:
    if w not in seen:
        seen.add(w)
        unique.append(w)
```

---

## 5. Bigrams (Adjacent Word Pairs)

```python
words = ["machine", "learning", "is", "fun"]

# As strings:
bigrams = [f"{a} {b}" for a, b in zip(words, words[1:])]
# -> ['machine learning', 'learning is', 'is fun']

# Count of unique bigrams:
len(set(zip(words, words[1:])))

# Using NLTK (returns tuples):
from nltk import bigrams as nltk_bigrams
list(nltk_bigrams(words))
# -> [('machine', 'learning'), ('learning', 'is'), ('is', 'fun')]
```

---

## 6. NLTK & spaCy Quick Reference (Backup for Older-Style Questions)

### NLTK
```python
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize, wordpunct_tokenize
from nltk.probability import FreqDist
from nltk.corpus import stopwords

word_tokenize("Can't stop.")       # -> ['Ca', "n't", 'stop', '.']
wordpunct_tokenize("Can't stop.")  # -> ['Can', "'", 't', 'stop', '.']  (splits ALL punctuation)
sent_tokenize("Hi! How are you?")  # -> ['Hi!', 'How are you?']

fd = FreqDist(words)               # like Counter, plus fd.most_common(n) and fd.plot()
nltk.pos_tag(words)                # e.g. [('She', 'PRP'), ('runs', 'VBZ')]
stop = set(stopwords.words("english"))
```

### spaCy
```python
import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("James works at Microsoft in California.")

# Nouns (common + proper)
nouns = [t.text for t in doc if t.pos_ in ("NOUN", "PROPN")]

# Pronouns
pronouns = [t.text for t in doc if t.pos_ == "PRON"]

# Named Entity Recognition (NER)
entities = [(e.text, e.label_) for e in doc.ents]
# -> [('James', 'PERSON'), ('Microsoft', 'ORG'), ('California', 'GPE')]
```

### File I/O
```python
with open("upper.txt", "r", encoding="utf-8") as f:
    content = f.read()

with open("lower.txt", "w", encoding="utf-8") as f:
    f.write(content.lower())
```

---

## 7. Standard PE `.py` File Template

```python
import re
from collections import Counter


def solve(text):
    # 1. Clean / tokenize
    # 2. Filter / count / transform
    # 3. Return result
    pass


if __name__ == "__main__":
    sample = "..."
    print(solve(sample))
```

---

## 8. Common Exam Traps & Submission Checklist

* **Punctuation attached to words:** Strip punctuation *before* checking `.islower()`, `len(w)`, or counting words — **except** when invalid punctuation should disqualify the whole token (e.g. `item#4` → split on whitespace first, then check `w.isalnum()`).
* **Empty strings from `re.split`:** Splitting `"Hello! World?"` on `[.!?]+` leaves a trailing `""`. Always filter with `if s.strip()`.
* **Acronyms vs. Capitalized words:** Check `[A-Z][a-z]+` (not just `w[0].isupper()`) when acronyms like `AI` should be excluded.
* **Submission format (wrong format = 0 marks):**
  * Folder name: `YourName_YourRollNumber_NLP301c` (e.g., `HungNT_SE09234_NLP301c`)
  * Separate files inside: `Q1.py`, `Q2.py`, `Q3.py`, `Q4.py`
