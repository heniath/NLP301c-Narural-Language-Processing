# NLP301c Mock PE — Set 1 (FA25–SP26 Style)

**Instructions:**
* Create 4 separate files in this folder: `Q1.py`, `Q2.py`, `Q3.py`, `Q4.py`.
* Total: **10 marks** (`2 + 2 + 3 + 3`).

---

## Question 1 (2 marks) — `Q1.py`

Write a program that reads a product review string and counts how many times each word appears.

**Requirements:**
* Ignore letter case.
* Remove punctuation marks (`.`, `,`, `!`, `?`).
* Ignore words with **fewer than 3 characters**.
* Output a dictionary sorted **alphabetically by word**.

**Example:**
* **Input:**
  ```text
  "This laptop is fast! Is it worth it? Yes, this laptop is very fast."
  ```
* **Output:**
  ```python
  {'fast': 2, 'laptop': 2, 'this': 2, 'very': 1, 'worth': 1, 'yes': 1}
  ```

---

## Question 2 (2 marks) — `Q2.py`

Write a program that extracts all valid **hashtags** from a social media post.

**Rules:**
* A hashtag starts with `#`.
* Immediately after `#`, it must begin with a **letter** (`A–Z` or `a–z`) and be followed by **letters or digits only** (so `#2026` is invalid, `#Python3` is valid).
* Returned hashtags must **not** contain `#` and must be **lowercase**.
* Do not include duplicates; **preserve order of first appearance**.

**Example:**
* **Input:**
  ```text
  "Loving #Python3 and #NLP! Check out #python3 tips for #2026 and #AI."
  ```
* **Output:**
  ```python
  ['python3', 'nlp', 'ai']
  ```

---

## Question 3 (3 marks) — `Q3.py`

Write a program that finds all **repeated bigrams** (two-word sequences appearing **more than once**) in a text.

**Requirements:**
* Ignore letter case.
* Ignore punctuation marks (`.`, `,`, `!`, `?`).
* Return a list of repeated bigrams formatted as `"word1 word2"`.
* Do not include duplicates; **preserve order of first appearance**.

**Example:**
* **Input:**
  ```text
  "Machine learning is fun! Machine learning helps build smart apps, and smart apps are useful."
  ```
* **Output:**
  ```python
  ['machine learning', 'smart apps']
  ```

---

## Question 4 (3 marks) — `Q4.py`

Write a program that checks whether a chatbot conversation contains any **repeated sentence**.

**Rules:**
* Sentences are separated by `.`, `!`, or `?`.
* Ignore letter case, commas (`,`), and extra spaces (leading, trailing, or multiple spaces between words).
* Return `True` if any sentence appears more than once, otherwise `False`.

**Examples:**
* **Input:**
  ```text
  "Hello, how are you? I am fine!   hello   how are you?"
  ```
  **Output:** `True`

* **Input:**
  ```text
  "AI is changing the world. NLP is a branch of AI!"
  ```
  **Output:** `False`
