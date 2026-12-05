# NLP301c Practical Exam (PE) Cheatsheet
> Past PEs (SU23–SP26) • Format: `4 Qs = 2+2+3+3 = 10 pts` • Focus: **strings, regex (`re`), `Counter`, order-preserving dedup, n-grams, booleans, NLTK/spaCy**.

## 1. Strings, Checks & Built-ins
| Op / Method | Effect / Output |
|---|---|
| `s.lower()` / `.upper()` / `.title()` | Case normalize (`"Hi".lower() -> "hi"`) |
| `s.strip()` / `s.strip(".,!?")` | Trim whitespace or specified chars from ends |
| `s.split()` / `s.split(",")` | Split on any whitespace (collapses runs) / exact sep |
| `" ".join(text.split())` | **Normalize messy spaces** (`" a  \tb " -> "a b"`) |
| `s.replace(a, b)` / `s.translate(str.maketrans("","",string.punctuation))` | Replace substring / strip **all** ASCII punct |
| `s[::-1]` / `w[:k]` / `w[-k:]` | Reverse (palindrome: `s == s[::-1]`) / first or last `k` |
| `w.isalpha()` / `.isdigit()` / `.isalnum()` | Letters only / digits only / letters+digits (no punct) |
| `w.islower()` / `.isupper()` / `.isspace()` | All lowercase / all uppercase / whitespace only |
| `w.startswith(("a","b"))` / `.endswith(("ing","ed"))` | Prefix / suffix check (accepts tuple!) |
| `s.find(sub)` / `s.count(sub)` / `len(x)` | First index (`-1` if missing) / occurrences / length |

## 2. Regular Expressions (`import re` — always use raw `r"..."`)
```python
re.findall(r"\d+", "Order 42 has 7")              # ['42', '7']  | with (...): returns ONLY group!
re.sub(r"[.,!?]", "", "Wait, really?!")            # "Wait really" | re.sub(r"[^\w\s]", "", s) -> no punct
[s.strip() for s in re.split(r"[.!?]+", txt) if s.strip()]  # split sentences, drop empty ""
m = re.search(pat, s, re.I)                        # first match anywhere (re.I = ignore case) -> m.group(0)
bool(re.fullmatch(r"[A-Za-z]\w*", tok))            # entire string matches pattern
```
| Token | Meaning | Token | Meaning |
|---|---|---|---|
| `[a-z]` / `[^a-z]` | In set / **NOT** in set | `+` / `*` / `?` | 1+ / 0+ / 0–1 (`+?` non-greedy) |
| `\d` `\w` `\s` | Digit / word `[A-Za-z0-9_]` / space | `{n}` `{n,}` `{n,m}` | Exact / ≥n / n..m reps |
| `\D` `\W` `\S` | Non-digit / non-word / non-space | `^` / `$` / `\b` | Start / end / word boundary |
| `(...)` / `(?:...)` | Capture group / **non-capturing** | `a\|b` / `(.)\1+` | OR / same char repeated 2+ |

### Ready-to-Use Exam Regex Recipes
```python
re.findall(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b", text)  # Emails (has @ and . after @)
re.findall(r"https?://\S+|www\.\S+", text)         # URLs
re.findall(r"#([A-Za-z][A-Za-z0-9]*)\b", text)     # #hashtags (letter first, strip #)
re.findall(r"@([A-Za-z0-9_]+)", text)              # @usernames (strip @)
re.findall(r"\$[A-Za-z]+\b", text)                 # $Tags (letters only, keep $)
re.findall(r"\b[A-Z][a-z]+\b", text)               # Capitalized word (skips ALL-CAPS 'AI')
re.findall(r"\b[A-Z]{2,}\b", text)                 # ALL-CAPS acronyms (2+ letters)
re.findall(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b", text)  # Multi-word Title Case (2+ words)
re.findall(r"-?\d+(?:\.\d+)?", text)               # Ints & floats (use (?:...)!)
re.findall(r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b", text)   # Dates (dd/mm/yyyy or mm-dd-yy)
re.findall(r"[A-Za-z]+", text)                     # Letter-only words
re.sub(r"(.)\1+", r"\1", text)                     # Collapse repeated chars ("heyyy" -> "hey")
```

## 3. Counting, Sorting, Sets & Grouping
```python
from collections import Counter, defaultdict
c = Counter(words)                                 # Counter({'dog': 3, 'cat': 1})
c.most_common(3)                                   # Top-3 [(word, count), ...]
dict(sorted(c.items()))                            # Dict sorted A->Z by key
sorted(c, key=lambda w: (-c[w], w))                # Keys by freq DESC, tie-break A->Z
sorted(c, key=lambda w: c[w])                      # Keys by freq ASC
any(v > 3 for v in c.values())                     # Any word repeats > 3 times? (spam check)
all(w.isalpha() for w in words)                    # Every word letters-only?
Counter(w1) == Counter(w2)                         # Same word freqs / anagram (ignores order)
max(words, key=len, default="")                    # Longest word (tie -> FIRST longest)
# Sets & Jaccard: s1 & s2 (common), s1 | s2 (union), s1 - s2 (only in s1)
jaccard = len(s1 & s2) / len(s1 | s2) if (s1 | s2) else 0.0
# Group by key (e.g. length):
g = defaultdict(list); [g[len(w)].append(w) for w in words]
```

## 4. Order-Preserving Dedup, Repeated Items & N-Grams
> **Trap:** Never use `list(set(xs))` when order of first appearance matters — `set` scrambles order!
```python
unique = list(dict.fromkeys(words))                # Dedup preserving first-appearance order (Py 3.7+)
# Seen-set pattern (when combining with filter/transform):
seen, out = set(), []
for w in words:
    if w not in seen: seen.add(w); out.append(w)
# Repeated items (freq > 1), order-preserving, no duplicates:
c = Counter(items); repeated = list(dict.fromkeys(x for x in items if c[x] > 1))
has_dup = len(items) != len(set(items))            # Fast bool check for any duplicate (e.g. sentences)
# N-grams (sliding window):
bigrams = [f"{a} {b}" for a, b in zip(words, words[1:])]          # ['machine learning', ...]
ngrams  = [" ".join(words[i:i+n]) for i in range(len(words)-n+1)] # General n-grams
n_uniq_bi = len(set(zip(words, words[1:])))                       # Unique bigram count
```

## 5. NLTK, spaCy, Sklearn & File I/O (Older-Style / Classic NLP)
```python
# NLTK
import nltk
from nltk.tokenize import word_tokenize, wordpunct_tokenize, sent_tokenize, RegexpTokenizer
from nltk.probability import FreqDist; from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
word_tokenize("Can't.")       # ['Ca', "n't", '.']   | wordpunct_tokenize -> ['Can', "'", 't', '.']
sent_tokenize("Hi! How?")     # ['Hi!', 'How?']      | RegexpTokenizer(r"\w+").tokenize(s)
FreqDist(words).most_common(5)# Like Counter + .plot()
stop = set(stopwords.words("english"))
PorterStemmer().stem("running")                      # "run"
WordNetLemmatizer().lemmatize("running", pos="v")    # "run" (pos: 'n','v','a','r')
nltk.pos_tag(words)           # Penn tags: NN*=noun, VB*=verb, JJ*=adj, RB*=adv, PRP=pronoun
list(nltk.ngrams(words, 2))   # Tuple n-grams (or nltk.bigrams(words))

# spaCy
import spacy; nlp = spacy.load("en_core_web_sm"); doc = nlp(text)
nouns = [t.text for t in doc if t.pos_ in ("NOUN", "PROPN")]      # PRON, VERB, ADJ, ADV
lemmas = [t.lemma_ for t in doc if not t.is_stop and not t.is_punct]
ents  = [(e.text, e.label_) for e in doc.ents]       # PERSON, ORG, GPE, LOC, DATE, MONEY

# TF-IDF & Cosine Similarity (sklearn)
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
X = TfidfVectorizer().fit_transform([doc1, doc2]); sim = cosine_similarity(X[0], X[1])[0, 0]

# File I/O
with open("in.txt", "r", encoding="utf-8") as f: text = f.read()  # or f.read().splitlines()
with open("out.txt", "w", encoding="utf-8") as f: f.write(text.lower())
```

## 6. PE Template, Traps & Submission Checklist
```python
import re
from collections import Counter

def solve(text: str):
    # 1. Normalize/clean -> 2. Tokenize/extract -> 3. Filter/count/dedup -> 4. Return
    pass

if __name__ == "__main__":
    print(solve("sample input"))
```
* **Punctuation order:** Strip punct *before* `len(w)`/`.islower()`/counting — **except** when invalid punct disqualifies a token (`item#4`: split on whitespace first, then check `w.isalnum()`).
* **`re.split` empties:** Splitting `"Hi! Bye?"` on `[.!?]+` leaves trailing `""` → always filter `if s.strip()`.
* **`re.findall` groups:** Any `(...)` makes `findall` return *only* group contents → use `(?:...)` for non-capturing!
* **Acronyms vs Capitalized:** Use `\b[A-Z][a-z]+\b` (not `w[0].isupper()`) to exclude `AI`/`NLP`.
* **Edge cases:** Handle empty strings (`default=""` in `max`, guard `len == 0` before dividing).
* **Submission (wrong format = 0 pts):** Folder `YourName_YourRollNumber_NLP301c` containing `Q1.py`, `Q2.py`, `Q3.py`, `Q4.py`.
