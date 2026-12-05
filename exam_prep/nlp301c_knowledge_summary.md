# NLP301c Complete Course Knowledge Summary

> **Sources synthesized:**
> 1. **Your 237-card deck** (`flashcards/nlp301c_flashcards.json`, covering 307 questions from 6 FPT past exams: `SP 2026 - FE`, `FA 2024 - FE`, `SU 2024 - TE1`, `SP 2024 - FE`, `SP 2024 - RE`, `SU 2023 - TE2`).
> 2. **External NLP301c flashcard & question banks** (FPT Quizlet sets, Studocu *"FE NLP301c"* banks, Ask4Help, Sanfoundry/Analytics Vidhya NLP quizzes).
> 3. **Official NLP301c Coursera syllabus** (*DeepLearning.AI Natural Language Processing Specialization*, Courses 1–4) + FPT Practical Exam (PE) Python/NLTK/spaCy scope.
>
> **Legend:** `★` = **High-Yield** (appeared in 2–4 past FPT exams) · `[+ Coursera / External]` = Knowledge from the NLP301c syllabus & external flashcard sets that is **under-represented or missing** in your 237-card deck.

---

## Quick Map: Where Our Deck vs. Other NLP301c Sets Overlap

| Knowledge Area | In Our 237 Cards | Additional Coverage in External / Coursera Sets |
|---|---|---|
| 1. NLP Fundamentals, Stages, Approaches & Ambiguity | **59 cards** (heaviest) | — |
| 2. Regex, Preprocessing & Tokenization | **11 cards** | Practical `re` / NLTK / spaCy recipes |
| 3. Morphology, Stemming, Lemmatization & FST | **31 cards** | Autocorrect & Minimum Edit Distance (DP) |
| 4. Syntax, CFG, Chunking & Parsing | **15 cards** | CYK / shift-reduce parsing intuition |
| 5. Semantics, Lexical Relations, WordNet & WSD | **22 cards** | Lesk algorithm, distributional hypothesis |
| 6. Discourse, Reference, Coreference & Pragmatics | **14 cards** | Grice's maxims, speech acts |
| 7. Language Models, N-grams, Smoothing & Perplexity | **9 cards** | Kneser-Ney, Backoff, Interpolation, `<UNK>` |
| 8. HMM, Markov Chains, Viterbi & POS Tagging | **17 cards** | Forward/Backward, Baum-Welch, log-space Viterbi |
| 9. IR, TF-IDF, Vector Spaces, PCA, LSH & LDA | **8 cards** | PCA steps, LSH & rotation matrix translation |
| 10. Text Classification, Logistic Regression & Naive Bayes | **10 cards** | Log-prior, log-likelihood ratio, error analysis |
| 11. Word Embeddings (Co-occurrence, Word2Vec, GloVe, FastText) | **9 cards** | CBOW math, Negative Sampling, subword embeddings |
| 12. Information Extraction & NER | **5 cards** | BIO/IOB tagging scheme, BiLSTM-CRF |
| 13. Neural Networks, RNN, GRU, LSTM & Siamese Networks | **14 cards** | GRU gates, BPTT, vanishing/exploding gradients, hard negatives |
| 14. Machine Translation, Attention, Transformers & LLMs | **5 cards** | Bahdanau/Luong, Scaled Dot-Product, Multi-Head, GPT, T5, Reformer |
| 15. Evaluation Metrics, Speech & Python NLP Tools | **8 cards** | BLEU math, ROUGE-1/2/L, PE coding patterns |

---

## 1. NLP Fundamentals, Architecture & Linguistics

### Core Definitions & Subfields
- **NLP (Natural Language Processing):** Interdisciplinary field combining **Computer Science, Artificial Intelligence, and Computational Linguistics** to enable computers to interact with human (natural) languages.
- **★ Two Main Subfields:**
  1. **Natural Language Understanding (NLU):** Interpreting and extracting meaning from human language.
  2. **Natural Language Generation (NLG):** Producing human-readable text.
     - **3 NLG Stages:** *Text Planning* (retrieve content) → *Sentence Planning* (choose words/phrases/tone) → **Text Realization** (map sentence plan into surface sentence structure).
     - **Intuitive NLG:** Explaining complex concepts in natural, easy-to-consume conversational language.
- **Inputs & Outputs:** **Speech and Written Text** (not raw images; images are computer vision).
- **Structured vs. Unstructured Data:** Free-form text (e.g., *customer reviews*) is **unstructured data**; tabular attributes (*age, gender, rating score*) are structured.
- **★ Corpus:** A large, structured collection of written or spoken documents belonging to a language, used for text analysis and model training. (Distinct from a *lexicon/dictionary*, which stores vocabulary entries.)
- **Core Component:** **Representation** (encoding text/meaning for computation).
- **Historical Foundations:** Automata Theory, Chomsky's Context-Free Grammars (CFG), Predicate & First-Order Logic *(NOT Compression Algorithms)*.
  - **Turing Test:** Proposed by **Alan Turing** (1950).
  - **Cognitive Science:** Linked to computer modeling by a **bidirectional feedback loop**.

### ★ The 5 Classic Processing Stages (Components) of NLP
1. **Morphological & Lexical Analysis:** Analyzes internal word structure (morphemes) and segments text into paragraphs, sentences, and words.
2. **Syntactic Analysis (Parsing):** Checks grammar and word order; transforms linear word sequences into structural parse trees.
3. **Semantic Analysis** *(3rd stage)*: Extracts literal/dictionary meaning of words, sentences, and utterances.
4. **Discourse Integration:** Connects meaning across sentences (how preceding and following sentences affect interpretation).
5. **Pragmatic Analysis:** Interprets intended meaning using real-world communicative and social context.

### ★ The 4 Approaches to NLP
| Approach | Also Known As | How It Works |
|---|---|---|
| **Symbolic** | Rule-based | Explicit representation of linguistic facts/rules, knowledge schemas, and formal algorithms. |
| **★ Statistical** | **Corpus-based** | Uses mathematical/probabilistic methods on large text corpora to generalize from real examples and overcome symbolic rigidity. |
| **Connectionist** | **Neural Networks** | Interconnected networks of simple processing units storing learned knowledge in connection **weights**. |
| **Hybrid** | — | Combines symbolic, statistical, and/or connectionist methods. |

- **Implementation:** Modern NLP is implemented via **Machine Learning & Statistical Inference**.

### ★ Major Tasks, Ambiguity & Empirical Laws
- **★ Major NLP Tasks:** Automatic Summarization (**Extractive** = copy unmodified sentences; **Abstractive** = generate paraphrased text), Machine Translation, Discourse Analysis, Question Answering (*Supervised, Unsupervised, Knowledge-based* — NOT *Sense Disambiguation approach*), NER, IR/IE, Sentiment Analysis, Speech Recognition.
- **★ Main Challenge of NLP:** **Handling Ambiguity** across all levels:
  - **Lexical:** Single word has multiple meanings (*bank*).
  - **Syntactic (Structural):** Multiple valid parse trees.
  - **Semantic:** Sentence/phrase meaning has multiple interpretations (e.g., *"The car hit the pole while it was moving"*).
  - **Scope:** Multiple orderings of logical **operators and quantifiers** (e.g., *every, some, not*).
  - **Pragmatic:** Surrounding context gives a phrase multiple intended meanings.
  - **★ Phonological:** Same pronunciation, different words/meanings (homophones like *there* vs *their*).
  - **Anaphoric / Referential:** Unclear pronoun antecedent.
- **Spelling Errors:** **Non-word error** (not in dictionary, e.g., *teh*) vs. **Real-word error** (valid dictionary word typed by mistake, e.g., *buckled* instead of *bucked*; requires context to fix).
- **Zipf's Law:** Word frequency is inversely proportional to rank ($f \propto 1/r$). If the most frequent word has relative frequency `1`, the 2nd most frequent is roughly `0.5`. Rare tail words dominate vocabulary size and necessitate smoothing.
- **Phonology vs. Phonetics:** **Phonology** studies sound patterns and rules in a language; **Phonetics** studies physical articulation and acoustics of sounds.
- **Preprocessing vs. Downstream Tasks:** Lowercasing, punctuation removal, stop-word removal, stemming/lemmatization are **preprocessing**; *Sentiment analysis* is a downstream task.
- **OCR Nuance:** Modern OCR pipelines often use NLP/language models for post-correction (GTU/FPT banks often mark *"OCR uses NLP"* = **TRUE**, though pure OCR is computer vision).
- **Exam-Bank Oddities (Appear in Past FPT Exams):**
  - *Basic Probability:* Even or prime on a die = `5/6`; odd or `> 4` on a die = `2/3`; queen, king, or heart in 52 cards = `(4+4+13-2)/52 = 19/52`; 3 boy band members out of 15 students = `1/5`.
  - *Data Mining / Coding Theory:* Frequent co-purchased items → **Association Rule Mining / Market Basket Analysis**; **K-Means** inputs = *number of clusters, number of centroids, distance metric* (NO class labels); Error-correcting codes = *Block, Convolutional, Turbo* (NOT *Passive*); Convolutional decoders = *Viterbi, Stack, Fano* (NOT *Ant Colony Optimization*).
  - *Neuro-Linguistic Programming slip-in:* *"Outcome thinking"* = *"Knowing what you want rather than what you don't want."*

---

## 2. Regular Expressions, Tokenization & Text Preprocessing

- **Regular Expression (Regex):** A pattern specifying a set of strings.
  - **Primitive Operations:** **Union (Disjunction)** (`|`, `[aA]`), **Concatenation**, **Kleene Closure (`*`)** *(NOT Conjunction, NOT Projection)*.
  - **Basic Patterns:** Disjunction, Caret (`^` start-of-line or negation inside `[^...]`), Ranges (`[0-9]`, `[a-z]`).
  - **Word Boundaries & Case:** `\b(one|two|three)\b` matches `"one"` only (case-sensitive, rejects `"TWO"`, `"onetwo"`, `"Onetwothree"`).
- **Tokenization:** Converting raw sentences/paragraphs into discrete word/subword tokens *(NOT stemming!)*.
- **Stop-Word Removal:** Filtering high-frequency, low-information function words (*and, is, a, an, the*). Typically follows tokenization.
- **★ Advantages of Word Normalization:** (1) **Reduces randomness/surface variation**, (2) **Reduces input dimensionality** *(does NOT increase false negatives as an "advantage")*.
- **Finite-State Automaton (FSA):** A computational model of behavior composed of **states, transitions, and actions** (accepts/rejects single-tape input).

---

## 3. Morphology & Autocorrect

### Core Linguistic Concepts
- **★ Morphology:** The study of the rules governing **word formation** and internal word structure.
- **★ Morphemes:** Smallest meaning-bearing units of a word.
  - **Free morphemes:** Can stand alone (*believe, dog*).
  - **★ Bound morphemes:** Cannot stand alone; must attach to another morpheme (*un-, -able, -ed*). Example: `unbelievable` = `un` + `believe` + `able`.
  - **Function morphemes** = **Closed-class morphemes** (prepositions, articles, pronouns) vs. Lexical/content = open-class.
- **★ Inflectional vs. Derivational Morphology:**
  | Feature | Inflectional | Derivational |
  |---|---|---|
  | Purpose | Expresses grammatical features (plural, tense, comparative) | Creates **new lexemes** |
  | Changes word category (POS)? | **No** | **Often Yes** (e.g., `computer` [N] → `computational` [Adj]) |
  | Changes core meaning? | Minimal (same lexeme) | **Yes** |
  | Affix inventory | Small, fixed | **Many more affixes** |
  | Position in English | **★ Suffixes only** (`-s, -ed, -ing, -er, -est`) | Prefixes and suffixes |
- **Cliticization:** Attaching a syntactic clitic to a host word (e.g., *'s*, *n't*).
- **Irregular Verbs:** Do not follow standard `-ed` past tense (e.g., *do, eat, go*).

### Stemming vs. Lemmatization
- **Stemming:** Strips prefixes/suffixes using a list of stems and heuristic replacement rules (e.g., **Porter Algorithm**, most widely used). Fast, but stems may not be valid dictionary words (`changing` → `chang`).
- **★ Lemmatization:** Converts inflected words to their **valid, meaningful dictionary base form (lemma)** using vocabulary + morphological analysis (`changing` → `change`).
- **★ Keyword Normalization Techniques:** Both **Stemming** and **Lemmatization** reduce word variants to base forms.

### Computational Morphology
- **★ Finite-State Transducer (FST):** An advanced version of **FSA** with **two tapes** (input & output) whose transitions are **labeled with symbol pairs**. Maps between two symbol sets and represents lexicons computationally.
- **★ Two-Level Morphology:** Components = **Lexicon, orthographic rules, and spelling variations**.
  - Underlying lexical representation of a word-form = **Morphophonemic** representation.
  - **Morphotactics:** Rules for *which* morphemes can attach to a stem and in *what order*.
  - **Orthographic Rules:** Rules for *spelling changes* during affixation (e.g., *fox + s → foxes*).
- **Paradigm-Based Approach:** A **paradigm** defines all word forms of a stem with feature structures; efficient for inflectionally rich languages.
- **Morphological Analyzer (Shrivastava et al., 2005):** Components = *recognition engine, identifying suffixes, and finding a stem within the input word algorithms*.

### `[+ Coursera C2W1]` Autocorrect & Minimum Edit Distance
- **4-Step Probabilistic Autocorrect Pipeline:** (1) Identify misspelled word (not in vocab), (2) Find strings $n$ edits away (1 or 2 edits via *Insert, Delete, Switch/Transpose, Replace*), (3) Filter candidates to real dictionary words, (4) Rank by word probability $P(w) = C(w)/V$.
- **Minimum Edit Distance (Levenshtein) via Dynamic Programming:**
  - Cost table $D[i, j]$ = min edits to convert prefix `source[:i]` to `target[:j]`.
  - Standard Coursera costs: **Insert = 1, Delete = 1, Replace = 2** (0 if characters match); classic Levenshtein uses Replace = 1.
  - Recurrence: $D[i,j] = \min\big(D[i-1,j] + \text{del},\; D[i,j-1] + \text{ins},\; D[i-1,j-1] + \text{sub}(s_i, t_j)\big)$.
  - Time & Space Complexity: $O(m \cdot n)$ (also used for string similarity and evaluation alignment).

---

## 4. Syntax, Formal Grammars & Parsing

- **★ Syntax Analysis (Parsing):** Operates at the **sentence level**; analyzes **strings** of symbols against formal grammar rules to check proper word ordering and transform linear word sequences into hierarchical structures (parse trees). Executed by a **Parser**.
- **Formal Languages / CFG:** Example: $L = \{a^n b^n c^m \mid m, n \ge 0\}$ requires equal counts of `a` and `b` followed by $\ge 0$ `c`'s (e.g., `"ab"` is valid with $n=1, m=0$).
- **Phrase Types:**
  - **★ Noun Phrase (NP):** Headed by a noun or pronoun + optional modifiers (e.g., *"a blue house"*).
  - **Verb Phrase (VP):** Headed by a verb + auxiliaries/complements/modifiers (e.g., *"was running quickly into the stadium"*).
  - **Prepositional Phrase (PP):** Preposition + NP (e.g., *"into the stadium"*).
- **Conjunctions:** `and`, `but`, `or` are coordinating conjunctions (`that` is a demonstrative/complementizer/relative pronoun, NOT a coordinating conjunction).
- **★ Chunking (Shallow Parsing):** Extracts flat, non-overlapping syntactic phrases (NP, VP) from unstructured text without building a full parse tree.
- **Full Parsing Techniques:**
  - **Constituency Parsing:** Decomposes sentences into nested phrase constituents (NP, VP detection).
  - **Dependency Parsing:** Identifies directed grammatical head–dependent links (**subject detection, object detection**).

---

## 5. Semantics, Lexical Relations, WordNet & WSD

- **Semantics vs. Pragmatics:** Both focus on **meaning** — Semantics on *literal* meaning, Pragmatics on *contextual* meaning.
- **★ Levels of Semantic Analysis:** **Word, Sentence, Utterance** *(NOT Character level)*.
- **★ Core Lexical Semantic Relations (Elements of Semantic Analysis):**
  - **Synonymy:** Words with very closely related meanings.
  - **Antonymy:** Words with opposite meanings.
  - **Hyponymy / Hypernymy:** Hierarchical *"is-a"* inclusion (`dog` is a hyponym of `animal`; `tubers` of `vegetables`; `coffee/tea/shake` of `beverage`).
  - **★ Polysemy:** Same word form with **related** meanings by extension/similarity (e.g., *foot* of a person / bed / mountain).
  - **Homonymy:** Same form (spelling & pronunciation) with **unrelated** meanings/origins (e.g., river *bank* vs. financial *bank*).
  - **Homophony:** Same pronunciation, different spelling/meaning (*through/threw*, *there/their*).
  - **Meronymy** (part–whole, e.g., *wheel–car*) vs. **Metonymy** (contextual association, e.g., *Crown* for monarchy).
- **WordNet:** Large Princeton **lexical database** grouping words into synonym sets (**synsets**).
  - **★ Measuring Semantic Relatedness on WordNet:** Measure the **shortest path** between two word senses in the hypernym/hyponym hierarchy.
- **★ Word Sense Disambiguation (WSD):** Resolves lexical/semantic ambiguity by picking the right sense of a polysemous word using context.
  - Among *CNN, Random Forest, Gradient Boosting*, **CNN** is best suited for polysemy because convolutional filters capture local n-gram context.

---

## 6. Discourse & Pragmatics

- **★ Discourse:** Operates above the sentence level — focuses on the **structure, organisation, and layout of a text**, and how a sentence's meaning depends on **preceding and following sentences**.
- **★ Pragmatic Analysis:** Deals with **overall communicative and social content** and situational context to derive meaningful use of language.
- **★ Context Types:**
  - **Co-textual Context (Co-text):** *"The knowledge of what has been said earlier"* in the discourse.
  - **Situational Context:** Physical time/place setting.
  - **Background Knowledge:** Shared cultural/world knowledge.
- **★ Reference Phenomena:**
  - **Indefinite Noun Phrases** (*a book*): Introduce **new** entities to the hearer into discourse context.
  - **Definite Noun Phrases** (*the book*): Refer to **previously introduced / known** entities.
  - **Anaphora:** Referring back to an entity previously introduced (the *antecedent*); *Cataphora* refers forward.
  - **Coreference Resolution:** Identifying **all mentions (referring expressions)** in a text that refer to the **same real-world entity**.
  - **Deixis:** Context-dependent pointing expressions — **Personal** (*"He doesn't know"*), Time (*now, yesterday*), Space (*here, there*), Social (*tu/vous, Sir*).

---

## 7. Language Models, N-grams, Smoothing & Perplexity

### N-grams & Counting
- **Markov Assumption:** Approximate $P(w_t \mid w_1 \dots w_{t-1}) \approx P(w_t \mid w_{t-n+1} \dots w_{t-1})$ (Bigram: $n=2$, Trigram: $n=3$).
- **Count Formula:** A sentence of $n$ words yields **$n - k + 1$** contiguous $k$-grams (so **$n - 2$ trigrams**, **$n - 1$ bigrams**).
- **Exam Trap (Stop-word + N-gram counting):** Check whether the question implies *distinct* unigrams (e.g., `"Delhi ... capital ... Mumbai ... financial ... capital ... India"` → 5 unique) and watch borderline stop words like `"one"`.

### MLE, Smoothing & Perplexity
- **Problems with Unsmoothed MLE:** Sparse-data unreliability, Out-of-Vocabulary (OOV) zero probabilities, overfitting. *(Smoothing is the **fix**, not a problem.)*
- **Narrow Training Corpus:** Causes probabilities to **fail to generalize**.
- **★ Smoothing Techniques:**
  - **Add-1 (Laplace):** $P(w_i \mid w_{i-1}) = \frac{C(w_{i-1}, w_i) + 1}{C(w_{i-1}) + V}$. **Assigns too much probability mass to unseen events** when $V$ is large.
  - **Add-$k$ (Lidstone):** Adds fractional $k$ ($0 < k < 1$). A **very small $k \to 0$** yields **high perplexity** on test sets with unseen n-grams (near-zero probability → huge log penalty).
  - **Good-Turing & Witten-Bell:** Better redistribution of probability mass from seen to unseen n-grams.
  - **`[+ Coursera C2W3]` Backoff & Interpolation:**
    - *Katz / Stupid Backoff:* Fall back to $(n-1)$-gram if $n$-gram count is 0 (Stupid Backoff multiplies by constant $\lambda \approx 0.4$).
    - *Linear Interpolation:* Weighted sum $\lambda_3 P(w_i|w_{i-2},w_{i-1}) + \lambda_2 P(w_i|w_{i-1}) + \lambda_1 P(w_i)$ with $\sum \lambda_k = 1$.
    - *Kneser-Ney Smoothing:* State-of-the-art n-gram smoothing using continuation probabilities.
    - *OOV Handling:* Replace rare words (count $\le$ threshold) with `<UNK>` token during training to build a closed vocabulary.
- **Perplexity (PP):**
  $$PP(W) = P(w_1, w_2, \dots, w_N)^{-1/N} = \exp\left(-\frac{1}{N} \sum_{i=1}^N \log P(w_i \mid w_{<i})\right)$$
  - **Lower perplexity = better model** (average branching factor).
  - Unsmoothed LM encountering an unseen test word → $P = 0 \implies \mathbf{PP = \infty}$ (**Infinity**).

---

## 8. HMM, Markov Chains, Viterbi & POS Tagging

### POS Tagging
- **Role:** Dynamically assigns parts of speech to words based on **sentence meaning and structure** *(NOT all POS for a stem)*.
- **★ Rule-Based POS Taggers:** Knowledge-driven, rely on **hand-written rules** *(rules are NOT built automatically)*.
- **Sequence Labeling Tasks:** POS tagging, Named Entity Recognition (NER), and Speech Recognition.

### Markov Chains & Hidden Markov Models (HMM)
- **★ Markov Chains:** Can have **more than one invariant (stationary) distribution** (when reducible with multiple closed communicating classes).
- **★ HMM Definition:**
  - Models the **joint distribution $P(H, O)$** where $H$ = **Hidden** state sequence, $O$ = **Observed** sequence.
  - State at each time step = a **single discrete random variable**; additional variables are added to the **temporal model**.
  - Conceptually combines **N-gram (Markov transitions) + Naive Bayes (generative emissions)**.
- **HMM Matrices** ($N$ hidden states, $V$ observable vocabulary words):
  - **State Transition Matrix $A$ (or $T$):** Dimensions **$N \times N$**; entry $a_{ij} = P(t_i \to t_j)$ represents probability of transitioning between states along their connections.
  - **Emission Probability Matrix $B$:** Dimensions **$N \times V$**; entry $b_{ik} = P(w_k \mid t_i)$.
  - **Smoothing in Transition Matrix:** Prevents zero probabilities from collapsing entire sequence probabilities and improves generalization.
- **The 3 Fundamental HMM Problems:**
  1. **Evaluation:** Compute $P(O \mid \lambda)$ → *Forward algorithm*.
  2. **Decoding:** Find the most likely hidden state sequence $\arg\max_H P(H \mid O)$ → **Viterbi algorithm**.
  3. **Learning:** Estimate $(A, B, \pi)$ from unlabeled data → *Baum-Welch (EM) algorithm*.
- **Viterbi Algorithm:**
  - Dynamic programming algorithm; retained best paths into each state at each step are called **survivors**.
  - Outputs the **best tag sequence** via backpointers (NOT a conditional probability; internally maximizes joint $P(W, T)$).
  - `[+ Coursera C2W2]` Implementation uses **log-probabilities** ($\log A + \log B$) to avoid numerical underflow, with two tables: `best_probs` ($N \times T$) and `best_paths` ($N \times T$) for backtracing.
- **CRF vs. MEMM vs. HMM:**
  - **HMM:** Generative, local transitions + word emissions.
  - **MEMM:** Discriminative, locally normalized (suffers from *label bias*).
  - **Conditional Random Fields (CRF):** Globally normalized discriminative model capturing **dependency between each state and the entire input sequence**.

---

## 9. Information Retrieval, TF-IDF, Vector Spaces, PCA, LSH & LDA

### IR vs. IE & TF-IDF
- **IR vs. IE (NOT the same):** **Information Retrieval (IR)** returns relevant *documents* matching query keywords; **Information Extraction (IE)** extracts *structured facts* (entities, relations, events) from text.
- **★ TF-IDF Formula:**
  $$\text{TF}(t, d) = \frac{K}{T}, \qquad \text{IDF}(t) = \log\!\left(\frac{N}{df_t}\right), \qquad \text{TF-IDF} = \text{TF} \times \text{IDF}$$
  - *Classic Exam Calculation:* Term appears $K$ times in a $T$-word doc and in $N/3$ of $N$ docs $\implies \text{TF-IDF} = \mathbf{K \cdot \log(3) / T}$.
- **★ Document-Term Matrix Dimensionality Reduction:** All three work: **(1) Keyword Normalization**, **(2) Latent Semantic Indexing (LSI / SVD)**, **(3) Latent Dirichlet Allocation (LDA)**.
- **★ Document Similarity Methods:** Word2Vec, Bag-of-Words, and Document-Term Matrix + **Cosine Similarity**.
- **LDA Hyperparameters:**
  - **$\alpha$ (Alpha):** Density/sparsity of **topics within documents**.
  - **$\beta$ (Beta):** Density/sparsity of **terms/words within topics**.

### `[+ Coursera C1W3–W4]` Vector Spaces, PCA, LSH & Translation
- **Euclidean Distance vs. Cosine Similarity:**
  - Euclidean distance $\|u - v\|_2$ is sensitive to **document length / vector magnitude**.
  - **Cosine Similarity** $\cos(\theta) = \frac{u \cdot v}{\|u\|\|v\|} \in [-1, 1]$ measures angle only (magnitude-invariant): near `1` = very similar, `0` = orthogonal/unrelated, `-1` = opposite.
- **PCA (Principal Component Analysis) Steps:** (1) Mean-normalize data ($X - \mu$), (2) Compute covariance matrix, (3) Compute eigenvectors & eigenvalues (SVD), (4) Project onto top-$k$ eigenvectors with largest eigenvalues (max variance).
- **Cross-Lingual Translation via Word Vectors:** Find linear transformation matrix $R$ minimizing Frobenius loss $\|XR - Y\|_F^2$ via gradient descent ($\nabla_R = \frac{2}{m} X^T(XR - Y)$), then find nearest target vector using **k-NN**.
- **Locality Sensitive Hashing (LSH):** Fast *approximate* nearest neighbors search.
  - Uses $n_{\text{planes}}$ random hyperplanes to split vector space into $2^{n_{\text{planes}}}$ buckets; sign of dot product $v \cdot p_i \ge 0$ yields a binary hash bit $\sum 2^i h_i$.
  - **Multi-Universe Hashing:** Build multiple independent hash tables (different random planes) to increase recall so true neighbors rarely miss each other across bucket boundaries.

---

## 10. Text Classification & Sentiment Analysis

- **★ Text Classification Pipeline Order:** `1. Text cleaning` → `2. Text annotation` → `5. Text to predictors` → `3. Gradient descent` → `4. Model tuning`.
- **Feature Engineering for Better Accuracy:** Term frequency counts, sentence vectors, POS tags, and dependency grammar features.

### Logistic Regression
- **Hypothesis (Sigmoid):** $\hat{y} = \sigma(w^T x + b) = \frac{1}{1 + e^{-(w^T x + b)}}$.
- **Cost Function (Cross-Entropy / Log Loss):**
  $$J = -\frac{1}{m}\sum_{i=1}^m \sum_{j=1}^c y_j^{(i)} \log\!\big(\hat{y}_j^{(i)}\big)$$
  - *Binary form:* $J = -\frac{1}{m}\sum_{i=1}^m [y^{(i)}\log\hat{y}^{(i)} + (1-y^{(i)})\log(1-\hat{y}^{(i)})]$.
  - **Why Log Loss instead of $1 - \hat{y}$?** Strongly penalizes confident wrong predictions, provides smooth/useful gradients for optimization, and converts sequence probability products into sums (avoiding numerical underflow).
- **`[+ Coursera C1W1]` Compact Tweet Representation:** Instead of a huge sparse $|V|$-dim vector, represent each tweet as a 3-dim vector $[1,\; \sum \text{posFreq}(w),\; \sum \text{negFreq}(w)]$; gradient update $\theta \leftarrow \theta - \frac{\alpha}{m} X^T(\hat{y} - y)$.

### Naive Bayes
- **★ Unsmoothed Class Prior (MLE):** $P(c) = \frac{\text{docs with label } c}{\text{total docs}}$ (e.g., 2 POS out of 3 docs $\implies P(\text{POS}) = 2/3$).
- **`[+ Coursera C1W2]` Sentiment Scoring with Log-Likelihood & Laplace Smoothing:**
  - Smoothed conditional probability: $P(w \mid c) = \frac{\text{freq}(w, c) + 1}{N_c + V_{\text{unique}}}$.
  - Score = **Log Prior** $\log\frac{D_{\text{pos}}}{D_{\text{neg}}}$ + $\sum_{w} \log\frac{P(w \mid \text{pos})}{P(w \mid \text{neg})}$ (positive score → POS, negative → NEG).
  - **Assumptions & Error Sources:** Conditional independence of words (ignores word order); fails on sarcasm/euphemisms, negation after stop-word/punctuation stripping, or neutral words.

### Sentiment Analysis Taxonomy
- **4 Approaches:** Dictionary-based, Lexicon-based, Machine Learning/Statistical, Concept-based.
- **★ Dictionary-Based Sentiment Analysis:** Relies on a **pre-defined list/dictionary of positive & negative sentiment-laden words**.
- **Types of Sentiment Analysis:** Emotion Detection, Aspect-based, Word-based *(NOT Bilingual)*.
- **Classic Tweet Sentiment Models:** **Naive Bayes and SVM**.

---

## 11. Word Embeddings

- **★ Discrete vs. Distributed Representations:**
  - **Discrete (integerized / one-hot) words:** Precursor to dense word vectors; sparse, high-dimensional, zero similarity between synonyms.
  - **Word Embeddings (Distributed):** Dense, low-dimensional continuous vectors capturing multiple semantic & syntactic dimensions (`king - man + woman ≈ queen`).
- **Two Families of Embeddings:**
  1. **Frequency / Co-occurrence Matrix-Based:** Vocab-by-vocab matrix counting how often two words appear in the same context window; reduced via **SVD** or **PCA**.
  2. **Prediction-Based:** Neural models like **Word2Vec**, **GloVe**, **FastText** *(TextBlob is a general Python NLP library, NOT a word embedding library)*.
- **★ Word2Vec Architectures:** Two distinct **shallow feedforward neural networks** (single hidden projection layer, NOT RNNs):
  - **CBOW (Continuous Bag-of-Words):** Predicts the **target (center) word** from surrounding **context words**.
  - **Skip-gram:** Predicts **surrounding context words** from the **target word** (better for rare words).
- **Cosine Similarity Check:** Dissimilar words have cosine similarity **near 0 or negative** (values $> 0.5$ indicate *high similarity*, NOT dissimilarity).
- **`[+ Coursera C2W4]` Word2Vec Training Details:**
  - Hidden layer activations: ReLU (or linear projection) → Output layer: Softmax over vocabulary $V$, trained with cross-entropy loss.
  - Extracting embeddings after training: use $W_1$, $W_2^T$, or average $\frac{W_1 + W_2^T}{2}$.
  - **Negative Sampling:** Replaces expensive full-vocab softmax with binary classification of true context pairs vs. $k$ randomly sampled noise words.
  - **GloVe:** Factorizes global log co-occurrence matrix. **FastText:** Represents words as bags of character n-grams (handles OOV and morphology).

---

## 12. Information Extraction & Named Entity Recognition (NER)

- **NER Definition:** Locates and classifies named entities (Person, Organization, Location, Date, Money) in text *(NOT mapping pronouns to nouns — that is Coreference Resolution)*.
- **Modeling Approaches:** **Feature-based** (CRF, MEMM) or **neural sequence labeling** (BiLSTM-CRF, Transformers).
- **RNN Architectures for NER:**
  - **Symmetric Many-to-Many RNN:** Predicts one entity tag per input token (equal input/output lengths).
  - **Asymmetric Many-to-Many RNN (Encoder-Decoder):** Generates a labeled output sequence whose length can differ from the input.
- **`[+ Coursera C3W3]` BIO Tagging Scheme:** Tags each token as `B-TYPE` (Beginning of entity), `I-TYPE` (Inside entity), or `O` (Outside any entity) to handle multi-word spans cleanly.

---

## 13. Neural Networks, RNNs, LSTMs & Siamese Networks

### Feedforward Neural Networks & Optimization
- **★ Structure:** Interconnected simulated neurons with an Input layer (1 per feature), one or more Hidden layers, and an Output layer (1 per target variable).
- **Feed Forward Models:** Both **Simple Perceptron** (single-layer → requires **linearly separable** data) and **Multilayer Perceptron (MLP)** (needed for non-linear boundaries like XOR).
- **★ Depth & Generalization:** More hidden layers do **NOT** automatically improve generalization on unseen inputs (risk of **overfitting** and vanishing gradients).
- **Diagnosing Training Loss:** If **training loss increases** over epochs, the **step size (learning rate) is too large** (overshooting/diverging).

### Sequence Models (RNN, GRU, LSTM)
- **Sequence Models in NLP:** **RNN, LSTM, Transformer, HMM** *(NOT Decision Tree, NOT Naive Bayes)*.
- **Vanilla LSTM Gates:** **3 gates** — **Input gate**, **Forget gate**, and **Output gate** *(there is NO "hidden gate" — only a hidden state $h_t$ and cell state $c_t$)*.
- **`[+ Coursera C3W1–W3]` Deep Sequence Details:**
  - **Vanishing / Exploding Gradients (BPTT):** Repeated matrix multiplication across long sequences causes gradients to shrink to 0 (forgetting long-range context) or blow up to NaN.
    - *Fix exploding:* **Gradient clipping**.
    - *Fix vanishing:* **LSTM / GRU gates**, ReLU, residual/skip connections, or Transformers.
  - **GRU (Gated Recurrent Unit):** Simplified gated RNN with **2 gates** — **Update gate** (how much past state to keep) and **Relevance/Reset gate** (how much past state matters for candidate) — no separate cell state; faster/fewer parameters than LSTM.
  - **Bidirectional RNN/LSTM:** Processes sequence left-to-right and right-to-left simultaneously (ideal for NER, POS tagging, classification; not for causal generation).

### Siamese Networks & Triplet Loss
- **Architecture:** Two identical subnetworks sharing the **exact same weights**, mapping two inputs (e.g., two Quora questions) to embeddings compared via cosine similarity.
- **Triplet Loss:** Operates on `(Anchor A, Positive P, Negative N)` tuples so that $A$ is **closer to $P$ than to $N$ by at least margin $\alpha$**:
  $$\mathcal{L}(A, P, N) = \max\big(d(A, P) - d(A, N) + \alpha,\; 0\big)$$
  - `[+ Coursera C3W4]` Using cosine similarity: $\max\big(\cos(A, N) - \cos(A, P) + \alpha,\; 0\big)$; trained efficiently using **hard negative mining** (selecting the closest/hardest negative in the batch).

---

## 14. Machine Translation, Attention, Transformers & Pretrained LMs

### Machine Translation & Decoding
- **★ Definition:** Automatically converts **one human language to another**.
- **Supervised MT Data:** **Labelled text** (parallel bilingual corpora of aligned source–target sentence pairs).
- **Primary Challenge:** **Different levels of ambiguities** across languages.
- **Beam Search:** Keeps top-$B$ partial translations at each step; typical NMT default beam width = **5** (larger beams add compute and can hurt BLEU via length bias).
- **`[+ Coursera C4W1]` Minimum Bayes Risk (MBR) Decoding:** Generates multiple candidate translations and picks the one with highest average similarity (e.g., ROUGE/BLEU) to all other candidates.

### Attention & Transformer Architecture
- **Attention Mechanism:** Allows decoder/model to dynamically focus on relevant input positions instead of compressing the whole input into one fixed-size bottleneck vector.
  - `[+ Coursera C4W1]` **Bahdanau (Additive)** vs. **Luong (Multiplicative / Dot-Product)** attention.
- **Transformer (Vaswani et al., 2017):** Built entirely around **self-attention** (parallelizable, no recurrence or convolution).
  - `[+ Coursera C4W2]` **Scaled Dot-Product Attention:**
    $$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$
  - **Multi-Head Attention:** Runs multiple parallel attention heads in distinct subspaces and concatenates outputs.
  - **3 Attention Patterns in a Transformer:**
    1. *Encoder Self-Attention:* Bidirectional (each token attends to all input tokens).
    2. *Decoder Causal (Masked) Self-Attention:* Masks future positions ($-\infty$ before softmax) so generation is autoregressive.
    3. *Encoder–Decoder Cross-Attention:* Queries from decoder, Keys & Values from encoder.
  - **Positional Encoding:** Sinusoidal or learned vectors added to embeddings so the attention layer knows token order.
  - **Teacher Forcing:** Feeding ground-truth previous target tokens into the decoder during training to stabilize & accelerate learning.

### Modern Pretrained Models & Transfer Learning
- **BERT:** **Bidirectional Encoder Representations from Transformers**.
  - Encoder-only architecture capturing **bidirectional context** simultaneously.
  - `[+ Coursera C4W3]` Pretrained with **Masked Language Modeling (MLM)** (15% tokens masked) + **Next Sentence Prediction (NSP)**; fine-tuned for QA, NER, classification.
- **`[+ Coursera C4W3–W4]` Other Key Architectures:**
  - **GPT:** Decoder-only Transformer using **unidirectional (causal)** left-to-right language modeling.
  - **T5 (Text-to-Text Transfer Transformer):** Encoder–Decoder Transformer framing *every* NLP task (translation, QA, summarization, classification) as text-to-text; pretrained with span corruption.
  - **Reformer:** Solves Transformer's $O(L^2)$ attention and memory bottleneck on very long sequences using:
    1. **LSH Attention:** Hashes similar $Q/K$ vectors into buckets → reduces complexity from $O(L^2)$ to **$O(L \log L)$**.
    2. **Reversible Residual Layers:** Recomputes activations during backpropagation instead of storing them for every layer, slashing memory use.

---

## 15. Evaluation Metrics, Speech & Python NLP Tooling

### Evaluation Metrics
- **Text Classification:** **Accuracy, Precision, Recall, F1-Score** (harmonic mean $\frac{2PR}{P+R}$).
- **Entity Recognition (NER):** **Precision, Recall, F-measure**.
- **Text Generation / Summarization / Translation:**
  - **ROUGE** = **Recall-Oriented Understudy for Gisting Evaluation** (recall-oriented n-gram/LCS overlap; primary metric for **summarization**).
  - **BLEU:** Precision-oriented modified n-gram overlap with a brevity penalty (primary metric for **machine translation**).

### Speech & Audio
- **Speech-to-Text (ASR):** Converts spoken audio clip into textual representation.
- **Text-to-Speech (TTS):** Synthesizes spoken audio from text.
- **★ Speech Segmentation:** Splits continuous speech audio into discrete words/phonemes; a **subtask of Speech Recognition**.

### Python NLP Libraries (FE & PE)
- **Dedicated Python NLP Libraries:** **NLTK** and **spaCy** *(vs. NumPy/Pandas = data, Matplotlib/Seaborn = plotting, OpenCV = vision, TensorFlow = general DL)*.
- **Key NLTK Tools (PE):** `word_tokenize`, `sent_tokenize`, `RegexpTokenizer`, `FreqDist`, `stopwords.words("english")`, `PorterStemmer`, `WordNetLemmatizer`, `pos_tag`, `ngrams`.
- **Key spaCy Tools (PE):** `spacy.load("en_core_web_sm")`, token attributes (`.pos_`, `.lemma_`, `.is_stop`, `.is_punct`), named entities (`doc.ents` → `e.text, e.label_`).
- **Key sklearn Tools (PE):** `TfidfVectorizer`, `cosine_similarity`.

---

## Study Strategy: High-Yield Priorities for the Exam

1. **Master the 61 High-Yield cards in your deck first** — Morphology, NLP Stages/Approaches, Ambiguity Types, Discourse/Reference, HMM/Viterbi, TF-IDF math, and Syntax/Chunking repeat verbatim across 2–4 past FPT exams.
2. **Don't skip the Coursera C1–C4 concepts marked `[+ Coursera]`** — recent exams (`SP 2026 - FE` onward!) are progressively adding more Coursera NLP Specialization questions (e.g., *Cross-Entropy Log Loss, Siamese Triplet Loss, Symmetric/Asymmetric RNN for NER, Beam Width, BERT, ROUGE, LDA $\alpha/\beta$*). Expect future FEs to test **Minimum Edit Distance, LSH, PCA, GRU vs LSTM, Scaled Dot-Product Attention, T5, and Reformer** next!
3. **Keep the ~12 ambiguous exam-bank cards in mind** (like `OCR uses NLP`, `Viterbi output`, `trigrams with "one"`, and `unigrams distinct vs total`) so you aren't caught off guard by wording quirks.
