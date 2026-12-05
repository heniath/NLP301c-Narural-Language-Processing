# NLP301c Mock PE — Set 2 (FA25–SP26 Style)

**Instructions:**
* Create 4 separate files in this folder: `Q1.py`, `Q2.py`, `Q3.py`, `Q4.py`.
* Total: **10 marks** (`2 + 2 + 3 + 3`).

---

## Question 1 (2 marks) — `Q1.py`

Write a program that cleans an elongated chat message and returns the **longest valid word** in lowercase.

**Requirements:**
* First, collapse consecutive duplicate characters into a single character (case-sensitive, e.g., `"Soooo"` → `"So"`, `"laaanguage"` → `"language"`).
* Split the cleaned text on whitespace.
* A token is valid **only if** it contains English letters only (no digits or punctuation attached, e.g., `AI2026` and `model#12345678` are invalid).
* Return the **longest** valid word in **lowercase**. If there is a tie, return the **first** longest word. If no valid word exists, return `""`.

**Example:**
* **Input:**
  ```text
  "Soooo   exciiited for AI2026, model#12345678 and laaanguage   leeearning is amaaazing"
  ```
* **Output:**
  ```python
  'language'
  ```

---

## Question 2 (2 marks) — `Q2.py`

Write a program that extracts all **multi-word Title Case phrases** from a paragraph.

**Rules:**
* A valid phrase consists of **2 or more consecutive** words where each word starts with a single uppercase letter followed by 1 or more lowercase letters (e.g., `"Data Scientist"`, `"New York"`).
* Ignore single capitalized words (e.g., `"Alice"`) and phrases containing ALL-CAPS acronyms (e.g., `"AI Engineer"`).
* Do not include duplicates; **preserve order of first appearance**.

**Example:**
* **Input:**
  ```text
  "Alice is a Data Scientist in New York. Her friend is an AI Engineer studying Machine Learning with another Data Scientist in San Francisco."
  ```
* **Output:**
  ```python
  ['Data Scientist', 'New York', 'Machine Learning', 'San Francisco']
  ```

---

## Question 3 (3 marks) — `Q3.py`

Write a program that extracts all valid **email addresses** from a text and counts how many **unique** email addresses belong to each domain.

**Requirements:**
* Ignore letter case when deduplicating email addresses (e.g., `alice@gmail.com` and `ALICE@gmail.com` count as the same email).
* Extract the domain (the part after `@`, in lowercase).
* Return a list of `(domain, count)` tuples sorted by **count descending**; if two domains have the same count, sort **alphabetically (A→Z)** by domain name.

**Example:**
* **Input:**
  ```text
  "Contact alice@gmail.com, BOB@fpt.edu.vn, charlie@gmail.com, ALICE@gmail.com, dave@yahoo.com, and eve@fpt.edu.vn. Ignore invalid@ and @nope.com."
  ```
* **Output:**
  ```python
  [('fpt.edu.vn', 2), ('gmail.com', 2), ('yahoo.com', 1)]
  ```

---

## Question 4 (3 marks) — `Q4.py`

Write a program that checks whether a message should be flagged as **spam**.

**Rules:**
A message is spam (return `True`) if **any** of the following conditions holds; otherwise return `False`:
1. The original message contains a `$Tag` — a `$` symbol immediately followed by 1 or more English letters (e.g., `$CASH`, `$FREE`; `$50` does **not** count).
2. After lowercasing, removing punctuation (`.`, `,`, `!`, `?`), and splitting on whitespace, **any word appears more than 3 times**.
3. The cleaned message has **at least 5 words** and its unique word ratio (`unique_words / total_words`) is **strictly less than `0.5`**.

**Examples:**
* **Input:** `"Buy now! Buy now! Buy now! Buy now!"` → **Output:** `True`
* **Input:** `"Win a prize today with $CASH bonus."` → **Output:** `True`
* **Input:** `"The exam costs $50 and starts on Monday morning."` → **Output:** `False`
* **Input:** `"Yes, yes!"` → **Output:** `False`
