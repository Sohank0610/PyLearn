"""Unit V, topic 27: Natural language processing (NLTK, spaCy, Gensim)."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    5,
    theory(
        """
        **Natural language processing (NLP)** teaches computers to work with human language: sorting customer reviews, filtering spam, powering search and translation. Text must first be broken into pieces and turned into numbers. You'll tokenise, remove stop words, stem and lemmatise, tag parts of speech, find names of people and places, build word vectors, and write a simple sentiment scorer in plain Python.
        """,
        [
            sec(
                "Tokenisation and stop words",
                """
                **Tokenisation** splits text into units called **tokens**, usually words and punctuation:

                `"PyLearn is great!"` → `["PyLearn", "is", "great", "!"]`

                Plain `text.split()` breaks only on spaces, so `"great!"` keeps its punctuation. Proper tokenisers (NLTK's `wordpunct_tokenize`, spaCy or a regular expression such as `re.findall(r"[a-z']+", text.lower())`) handle punctuation, contractions and numbers.

                **Stop words** are very common words (`the`, `is`, `and`, `a`, `of`) that carry little meaning on their own. Removing them shrinks the data and lets important words stand out for tasks such as topic detection. But be careful: for sentiment, words like `not` matter ("not good"), so don't remove them blindly. **Lowercasing** is usually the first step, so "Great" and "great" count as the same word.
                """,
                """
                import re
                text = "The movie was NOT good, but the songs were great!"
                tokens = re.findall(r"[a-z']+", text.lower())
                stop_words = {"the", "was", "but", "were", "a", "is"}
                content = [t for t in tokens if t not in stop_words]
                # ['movie', 'not', 'good', 'songs', 'great']
                """,
            ),
            sec(
                "Stemming vs lemmatisation",
                """
                Both reduce words to a base form, so "playing", "played" and "plays" are treated as one word.

                - **Stemming** chops off endings with simple rules. It's fast but crude: the **Porter stemmer** turns `studies` into `studi` and `happiness` into `happi`, which aren't real words. NLTK's `PorterStemmer` and `SnowballStemmer` need no downloads, so they run in your browser.
                - **Lemmatisation** uses a dictionary and the word's part of speech to return a real **lemma**: `studies` → `study`, `mice` → `mouse`, `was` → `be`. It's more accurate but slower and needs language data (spaCy models or NLTK's WordNet).

                Use stemming for quick search indexing and lemmatisation when meaning matters, as in chatbots and analytics.
                """,
                """
                from nltk.stem import PorterStemmer
                stemmer = PorterStemmer()
                [stemmer.stem(w) for w in ["studies", "running", "happiness"]]
                # ['studi', 'run', 'happi']

                # spaCy lemmas: studies -> study, running -> run, was -> be
                """,
            ),
            sec(
                "POS tagging and named entity recognition",
                """
                **Part-of-speech (POS) tagging** labels each token with its grammatical role: noun (`NOUN`), proper noun (`PROPN`), verb (`VERB`), adjective (`ADJ`) and so on. It helps lemmatisation, grammar checking and extracting key phrases such as "noun + noun" combinations.

                **Named entity recognition (NER)** finds real-world names in text and classifies them: people (`PERSON`), organisations (`ORG`), places (`GPE`), dates (`DATE`), money (`MONEY`). For example, in "Sundar Pichai visited Bengaluru in March", NER finds a person, a place and a date.

                **spaCy** does both with a pre-trained pipeline: `nlp = spacy.load("en_core_web_sm")`, then `doc = nlp(text)` gives `token.pos_`, `token.lemma_` and `doc.ents`. spaCy and its models are too large for the browser, so the example shows real output with a Colab link.
                """,
                """
                import spacy
                nlp = spacy.load("en_core_web_sm")
                doc = nlp("Sundar Pichai visited Bengaluru in March.")
                [(t.text, t.pos_) for t in doc]
                [(e.text, e.label_) for e in doc.ents]
                """,
            ),
            sec(
                "Bag of words and word embeddings",
                """
                Models need numbers, not text.

                - **Bag of words (BoW)** represents a document by **word counts**, ignoring order: "good movie, good songs" → `{good: 2, movie: 1, songs: 1}`. scikit-learn's `CountVectorizer` builds this for many documents, and **TF-IDF** down-weights words that appear everywhere. It's simple and works well for spam filters and topic classification.
                - **Word embeddings** represent each word as a dense vector (for example 50-300 numbers) learned from context, so words used similarly get similar vectors: `king - man + woman ≈ queen`. **Word2Vec** (in **Gensim**) learns them from a corpus.

                BoW can't tell that "excellent" and "great" are similar; embeddings can. Modern models (BERT, GPT) go further with contextual embeddings that change with the sentence.
                """,
                """
                from collections import Counter
                Counter("good movie good songs".split())   # bag of words

                from gensim.models import Word2Vec
                model = Word2Vec(sentences, vector_size=20, window=2, min_count=1, seed=1)
                model.wv.most_similar("python")
                """,
            ),
        ],
        [
            "Tokenisation splits text into tokens; lowercase first so words match.",
            "Stop words are common words often removed, but keep negations like \"not\" for sentiment.",
            "Stemming chops endings by rules (fast, may produce non-words); lemmatisation returns real dictionary forms.",
            "POS tagging labels grammatical roles; NER finds people, places, organisations and dates.",
            "Bag of words counts words and ignores order; TF-IDF down-weights very common words.",
            "Word2Vec embeddings place similar words close together as vectors.",
            "Rule-based sentiment scorers count positive and negative words and handle negation.",
        ],
        [
            "Splitting on spaces only, so punctuation stays attached to words.",
            "Removing \"not\" as a stop word in sentiment analysis, which flips the meaning.",
            "Expecting stems to be real words (`studi`, `happi`).",
            "Forgetting to lowercase, so \"Good\" and \"good\" are counted separately.",
            "Training Word2Vec on a tiny corpus and trusting its similarities too much.",
        ],
    ),
    [
        ex(
            "Tokens, stop words, bag of words and a sentiment score",
            '''
            import re
            from collections import Counter

            review = "The food was great and the service was quick, but the dessert was not good."
            tokens = re.findall(r"[a-z']+", review.lower())
            print("Tokens:", tokens)

            stop_words = {"the", "was", "and", "but", "a", "an", "is"}
            content = [t for t in tokens if t not in stop_words]
            print("Without stop words:", content)
            print("Bag of words:", dict(Counter(content)))

            positive, negative = {"great", "good", "quick", "tasty"}, {"bad", "slow", "cold"}
            score = 0
            for i, word in enumerate(tokens):
                value = 1 if word in positive else -1 if word in negative else 0
                if value and i > 0 and tokens[i - 1] == "not":
                    value = -value                      # "not good" counts as negative
                score += value
            print("Sentiment score:", score, "->", "positive" if score > 0 else "negative" if score < 0 else "neutral")
            ''',
            """
            A regular expression extracts lowercase word tokens without punctuation. Removing stop words leaves the meaningful words, and `Counter` turns them into a bag of words. The scorer adds +1 for positive words and -1 for negative ones, and flips a word's value when it follows "not", which is why "not good" lowers the score. We kept "not" in the token list on purpose.
            """,
        ),
        ex(
            "NLTK tokenisers and stemmers (no downloads needed)",
            '''
            from nltk.stem import PorterStemmer, SnowballStemmer
            from nltk.tokenize import TreebankWordTokenizer, wordpunct_tokenize

            sentence = "Students aren't studying; they're playing cricket since 9 a.m."
            print("split():", sentence.split())
            print("wordpunct:", wordpunct_tokenize(sentence))
            print("treebank:", TreebankWordTokenizer().tokenize(sentence))

            porter, snowball = PorterStemmer(), SnowballStemmer("english")
            words = ["studies", "studying", "played", "happiness", "generously", "running"]
            for w in words:
                print(f"{w:<11} porter: {porter.stem(w):<9} snowball: {snowball.stem(w)}")
            ''',
            """
            Different tokenisers make different choices: `split()` keeps punctuation attached, `wordpunct_tokenize` splits every punctuation mark, and the Treebank tokenizer splits contractions like "aren't" into "are" and "n't". The two stemmers chop word endings with rules, which is why some stems ("studi", "happi") aren't real words. These NLTK tools need no data downloads, so they run in your browser.
            """,
        ),
        ex(
            "spaCy: lemmas, POS tags and named entities",
            '''
            import spacy

            nlp = spacy.load("en_core_web_sm")
            doc = nlp("Sundar Pichai met students at IIT Bombay in March and spoke about better AI tools worth $10 million.")

            print(f"{'token':<10} {'lemma':<10} {'POS'}")
            for token in doc:
                if not token.is_punct:
                    print(f"{token.text:<10} {token.lemma_:<10} {token.pos_}")

            print("Named entities:")
            for ent in doc.ents:
                print(f"  {ent.text:<15} {ent.label_:<8} {spacy.explain(ent.label_)}")
            ''',
            """
            spaCy's small English pipeline tokenises the sentence, assigns each token a lemma (its dictionary form, so "met" becomes "meet") and a part of speech, and finds named entities. Look closely: this small, fast model gets the date, the money and IIT Bombay right, but labels "Sundar Pichai" as an organisation and "AI" as a place. Bigger models (`en_core_web_lg`, `en_core_web_trf`) make fewer mistakes, so always check NER output. spaCy can't run in the browser, so this is the real output from running it locally.
            """,
            runnable=False,
            local=True,
        ),
        ex(
            "Gensim Word2Vec on a tiny corpus",
            '''
            from gensim.models import Word2Vec

            corpus = [
                "python is a programming language".split(),
                "java is a programming language".split(),
                "python and java are popular languages".split(),
                "cricket is a popular sport".split(),
                "football is a popular sport".split(),
                "students learn python and java".split(),
                "students play cricket and football".split(),
            ] * 50                                         # repeat so the tiny corpus has enough examples

            model = Word2Vec(corpus, sg=1, vector_size=10, window=2, min_count=1, epochs=100, seed=1, workers=1)
            print("Vector size for 'python':", model.wv["python"].shape)
            print("Most similar to 'python':", [(w, round(float(s), 2)) for w, s in model.wv.most_similar("python", topn=3)])
            print("Most similar to 'cricket':", [(w, round(float(s), 2)) for w, s in model.wv.most_similar("cricket", topn=3)])
            print("similarity(python, java):", round(float(model.wv.similarity("python", "java")), 2))
            print("similarity(python, cricket):", round(float(model.wv.similarity("python", "cricket")), 2))
            ''',
            """
            Word2Vec (here the skip-gram variant, `sg=1`) learns a 10-number vector for every word from the words around it. Words used in similar contexts end up with similar vectors, so "python" lands close to "java" (both appear near "programming language") while "cricket" lands close to "football", and the python-cricket similarity is much lower. With such a tiny corpus the numbers are rough; real embeddings are trained on millions of sentences. Gensim can't run in the browser, so this is real output from running it locally.
            """,
            runnable=False,
            local=True,
        ),
    ],
    [
        mcq(
            "What does tokenisation do?",
            ["Splits text into smaller units such as words", "Translates text", "Removes all punctuation from a file", "Encrypts text"],
            "Splits text into smaller units such as words",
            "Tokens are the basic units (usually words and punctuation) that later NLP steps work with.",
        ),
        mcq(
            "Which is a key difference between stemming and lemmatisation?",
            [
                "Lemmatisation returns real dictionary words; stemming may not",
                "Stemming is always more accurate",
                "Lemmatisation only works on numbers",
                "There is no difference",
            ],
            "Lemmatisation returns real dictionary words; stemming may not",
            "A stemmer may turn \"studies\" into \"studi\", while a lemmatiser returns \"study\".",
        ),
        mcq(
            "In sentiment analysis, why shouldn't you always remove the word \"not\"?",
            ["It reverses the meaning of the next word", "It is too short", "Tokenisers can't handle it", "It is a proper noun"],
            "It reverses the meaning of the next word",
            "\"not good\" is negative; removing \"not\" would leave \"good\" and flip the sentiment.",
        ),
        mcq(
            "What does named entity recognition find?",
            ["Names of people, places, organisations and dates", "Every verb in a sentence", "Spelling mistakes", "The language of the text"],
            "Names of people, places, organisations and dates",
            "NER labels spans such as PERSON, ORG, GPE (places) and DATE.",
        ),
        out(
            "What is printed?",
            '''
            text = "Chai, please! Chai is life."
            print(text.split())
            ''',
            "`split()` breaks only on whitespace, so the commas and exclamation marks stay attached to the words.",
        ),
        out(
            "What is the output?",
            '''
            import re
            from collections import Counter
            words = re.findall(r"[a-z]+", "Good food, GOOD service, good vibes".lower())
            print(Counter(words).most_common(2))
            ''',
            "After lowercasing, \"good\" appears 3 times. The other words appear once each, and the first of them (\"food\") is listed second.",
        ),
        out(
            "What does this print?",
            '''
            stop = {"is", "the", "a"}
            tokens = ["the", "movie", "is", "a", "hit"]
            kept = [t for t in tokens if t not in stop]
            print(kept, len(tokens) - len(kept))
            ''',
            "The three stop words are removed, leaving `movie` and `hit`. 5 - 2 = 3 tokens were dropped.",
        ),
        fill(
            "Fill in the string method that makes \"Great\" and \"great\" count as the same word.",
            '''
            words = ["Great", "great", "GREAT"]
            print(set(w.____() for w in words))
            ''',
            "lower",
            "Lowercasing every token before counting merges the different capitalisations into one word.",
        ),
        fill(
            "Fill in the collections class that builds a bag of words.",
            '''
            from collections import ____
            print(Counter("to be or not to be".split()))
            ''',
            "Counter",
            "`Counter` counts how many times each token appears: a bag-of-words representation.",
        ),
        fill(
            "Fill in the NLTK stemmer class used here.",
            '''
            from nltk.stem import PorterStemmer
            stemmer = ____()
            print(stemmer.stem("running"))
            ''',
            "PorterStemmer",
            "`PorterStemmer().stem(\"running\")` returns \"run\" by stripping the \"-ning\" ending with its rules.",
        ),
    ],
    [
        iv(
            "basic",
            "What is NLP and where is it used?",
            """
            **Natural language processing** enables computers to understand, analyse and generate human language. Applications:

            - sentiment analysis of reviews and social media
            - spam and fake-news detection
            - search engines and autocomplete
            - chatbots and virtual assistants
            - machine translation, such as Hindi ↔ English
            - extracting information from documents (resumes, invoices, legal contracts)

            💡 Interview tip: mention an Indian-language use case; multilingual NLP is a growing area employers value.
            """,
        ),
        iv(
            "basic",
            "What is the difference between stemming and lemmatisation?",
            """
            Both reduce words to a base form:

            - **Stemming** strips suffixes with heuristic rules (Porter, Snowball). It's fast but may produce non-words: `studies` → `studi`.
            - **Lemmatisation** uses vocabulary and part-of-speech information to return the dictionary form: `studies` → `study`, `better` → `good`, `was` → `be`.

            Stemming suits search indexing at scale; lemmatisation suits tasks where accurate meaning matters.

            💡 Interview tip: use `better → good` as the example; stemming can't do that, lemmatisation can.
            """,
        ),
        iv(
            "basic",
            "What are stop words? Should you always remove them?",
            """
            Stop words are very frequent function words (`the`, `is`, `in`, `and`) that carry little topic information. Removing them reduces noise and dimensionality for tasks like topic classification and keyword extraction.

            **Not always**, though: for sentiment ("not good"), question answering, translation and modern transformer models, stop words carry meaning and are usually kept.

            💡 Interview tip: the "not good" counter-example is exactly what interviewers hope you'll raise.
            """,
        ),
        iv(
            "basic",
            "What is tokenisation and why isn't `split()` enough?",
            """
            Tokenisation breaks text into tokens. `str.split()` only splits on whitespace, so it leaves punctuation attached (`"great!"`), mishandles contractions (`"don't"`) and fails for languages without spaces (Chinese, Japanese). Real tokenisers handle punctuation, numbers, URLs, emojis and contractions.

            Modern models use **sub-word tokenisers** (BPE, WordPiece), which split rare words into pieces: `"unbelievable"` → `"un", "believ", "able"`.

            💡 Interview tip: mentioning sub-word tokenisation connects basic NLP to how LLMs actually work.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between bag of words, TF-IDF and word embeddings?",
            """
            - **Bag of words**: a vector of raw word counts per document. Simple, sparse, ignores order and meaning.
            - **TF-IDF**: counts weighted by how rare a word is across documents, so distinctive words get higher weight than ubiquitous ones.
            - **Word embeddings** (Word2Vec, GloVe, fastText): dense vectors learned from context, where similar words have similar vectors.

            BoW and TF-IDF work well with linear models for classification; embeddings capture similarity and feed neural networks.

            💡 Interview tip: say "sparse vs dense"; it's the cleanest way to contrast them.
            """,
        ),
        iv(
            "intermediate",
            "How does Word2Vec learn word vectors?",
            """
            Word2Vec trains a shallow neural network on a simple prediction task over a sliding window of words:

            - **Skip-gram**: predict the surrounding words from the centre word.
            - **CBOW**: predict the centre word from its surrounding words.

            The learned weights become the word vectors. Words appearing in similar contexts get similar vectors (the "distributional hypothesis": you know a word by the company it keeps), which enables analogies like `king - man + woman ≈ queen`.

            💡 Interview tip: quoting the distributional hypothesis shows you understand *why* embeddings work.
            """,
        ),
        iv(
            "intermediate",
            "What is named entity recognition, and how would you use it in a project?",
            """
            **NER** identifies spans of text that refer to real-world entities and classifies them: `PERSON`, `ORG`, `GPE` (countries and cities), `DATE`, `MONEY`, `PRODUCT` and so on.

            Uses: extracting names and companies from resumes, pulling amounts and dates from invoices, linking news articles to companies for stock analysis, and anonymising personal data.

            ```python
            doc = nlp("Infosys opened an office in Pune in 2024.")
            [(e.text, e.label_) for e in doc.ents]
            ```

            💡 Interview tip: mention fine-tuning NER on domain data; generic models miss domain-specific entities.
            """,
        ),
        iv(
            "intermediate",
            "How would you build a simple sentiment analyser?",
            """
            1. **Rule/lexicon-based**: a list of positive and negative words with scores, plus rules for negation ("not good") and intensifiers ("very good"). Tools like VADER do this well for social media.
            2. **Classic ML**: TF-IDF features with logistic regression or Naive Bayes, trained on labelled reviews.
            3. **Deep learning**: fine-tune a pre-trained transformer (DistilBERT) for the best accuracy.

            Evaluate with precision, recall and F1, and watch out for sarcasm and domain words.

            💡 Interview tip: present the three levels as a progression; it shows you can choose by budget and accuracy needs.
            """,
        ),
        iv(
            "advanced",
            "What are contextual embeddings, and how do they differ from Word2Vec?",
            """
            Word2Vec gives each word **one fixed vector**, so "bank" means the same in "river bank" and "bank loan". **Contextual embeddings** from transformer models (BERT, GPT) compute a **different vector for each occurrence**, based on the whole sentence, using self-attention.

            This captures word sense, word order and long-range dependencies, and is why transformers dominate modern NLP tasks: classification, NER, question answering and generation.

            💡 Interview tip: the "bank" example makes the difference instantly clear.
            """,
        ),
        iv(
            "advanced",
            "What are the main steps of a typical NLP pipeline?",
            """
            1. **Collect and clean** text: remove HTML, normalise unicode, handle emojis and URLs.
            2. **Tokenise**, lowercase, and optionally remove stop words and lemmatise.
            3. **Vectorise**: bag of words, TF-IDF, embeddings or transformer encodings.
            4. **Model**: a classifier, sequence tagger or generator.
            5. **Evaluate** with suitable metrics (F1 for classification, BLEU for translation) and inspect errors.
            6. **Deploy and monitor** for data drift, such as new slang or new product names.

            With transformers, steps 2-3 are handled by the model's own tokenizer.

            💡 Interview tip: mention data drift monitoring; it shows production awareness beyond notebooks.
            """,
        ),
    ],
    [
        prob(
            "nlp-tokenize",
            "Tokenise text",
            "easy",
            """
            Write `tokenize(text)` that returns a list of lowercase word tokens containing only letters and apostrophes (use `re.findall`). Numbers and punctuation are dropped.

            **Example:** `tokenize("PyLearn is GREAT, isn't it?")` returns `["pylearn", "is", "great", "isn't", "it"]`.
            """,
            "tokenize",
            '''
            import re


            def tokenize(text):
                """Return lowercase word tokens (letters and apostrophes only)."""
                return text.split()
            ''',
            [
                ('("PyLearn is GREAT, isn\'t it?",)', "['pylearn', 'is', 'great', \"isn't\", 'it']"),
                ('("Chai... chai!!",)', "['chai', 'chai']"),
                ('("",)', "[]"),
                ('("Room 101 opens at 9am",)', "['room', 'opens', 'at', 'am']"),
                ('("  spaces   everywhere ",)', "['spaces', 'everywhere']"),
            ],
            [
                "Lowercase first with `text.lower()`.",
                "`re.findall(r\"[a-z']+\", ...)` returns every run of letters and apostrophes.",
            ],
            '''
            import re


            def tokenize(text):
                """Return lowercase word tokens (letters and apostrophes only)."""
                return re.findall(r"[a-z']+", text.lower())
            ''',
        ),
        prob(
            "nlp-word-freq",
            "Top words without stop words",
            "medium",
            """
            Write `word_freq(text, n)` that tokenises the text into lowercase letter-only words, removes the stop words `{"the", "a", "an", "is", "and", "of", "to", "in"}`, and returns the `n` most common words as a list of `(word, count)` tuples, most frequent first. Ties keep the order in which words first appear.

            **Example:** `word_freq("The cat and the hat sat on the mat. The cat ran.", 2)` returns `[("cat", 2), ("hat", 1)]`.
            """,
            "word_freq",
            '''
            import re
            from collections import Counter

            STOP = {"the", "a", "an", "is", "and", "of", "to", "in"}


            def word_freq(text, n):
                """Return the n most common non-stop words as (word, count) tuples."""
                return []
            ''',
            [
                ('("The cat and the hat sat on the mat. The cat ran.", 2)', "[('cat', 2), ('hat', 1)]"),
                ('("Python python PYTHON java", 1)', "[('python', 3)]"),
                ('("the a an is", 3)', "[]"),
                ('("good food good service good vibes great food", 3)', "[('good', 3), ('food', 2), ('service', 1)]"),
                ('("", 5)', "[]"),
            ],
            [
                "Tokenise with `re.findall(r\"[a-z]+\", text.lower())` and keep only words not in `STOP`.",
                "`Counter(words).most_common(n)` sorts by count and keeps first-appearance order for ties.",
            ],
            '''
            import re
            from collections import Counter

            STOP = {"the", "a", "an", "is", "and", "of", "to", "in"}


            def word_freq(text, n):
                """Return the n most common non-stop words as (word, count) tuples."""
                words = [w for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP]
                return Counter(words).most_common(n)       # ties keep insertion order
            ''',
        ),
        prob(
            "nlp-sentiment",
            "Rule-based sentiment with negation",
            "hard",
            """
            Write `sentiment(text)` that returns `"positive"`, `"negative"` or `"neutral"`:

            - tokenise into lowercase letter/apostrophe words
            - positive words: `good, great, excellent, love, tasty, quick`, each worth +1
            - negative words: `bad, poor, terrible, hate, slow, cold`, each worth -1
            - if a sentiment word comes **right after** `not`, `never` or `no`, flip its value
            - if it comes right after `very`, double its value (and if `not very good` appears, treat it as `not` + double: -2)

            Return based on the sign of the total score.

            **Example:** `sentiment("The food was not good and the service was very slow")` returns `"negative"`.
            """,
            "sentiment",
            '''
            import re

            POSITIVE = {"good", "great", "excellent", "love", "tasty", "quick"}
            NEGATIVE = {"bad", "poor", "terrible", "hate", "slow", "cold"}
            NEGATIONS = {"not", "never", "no"}


            def sentiment(text):
                """Return 'positive', 'negative' or 'neutral' using the word rules."""
                return "neutral"
            ''',
            [
                ('("The food was not good and the service was very slow",)', "'negative'"),
                ('("I love the tasty biryani",)', "'positive'"),
                ('("The train arrived at noon",)', "'neutral'"),
                ('("Not bad at all, the staff were never slow",)', "'positive'"),
                ('("Good dosa but not very good chutney",)', "'negative'"),
            ],
            [
                "Loop with `enumerate(tokens)`; give each word +1, -1 or 0, then look at `tokens[i - 1]` (and `tokens[i - 2]`).",
                "Apply `very` first (double), then a negation one or two words back flips the sign.",
            ],
            '''
            import re

            POSITIVE = {"good", "great", "excellent", "love", "tasty", "quick"}
            NEGATIVE = {"bad", "poor", "terrible", "hate", "slow", "cold"}
            NEGATIONS = {"not", "never", "no"}


            def sentiment(text):
                """Return 'positive', 'negative' or 'neutral' using the word rules."""
                tokens = re.findall(r"[a-z']+", text.lower())
                score = 0
                for i, word in enumerate(tokens):
                    value = 1 if word in POSITIVE else -1 if word in NEGATIVE else 0
                    if not value:
                        continue
                    prev = tokens[i - 1] if i >= 1 else ""
                    prev2 = tokens[i - 2] if i >= 2 else ""
                    if prev == "very":
                        value *= 2                               # intensifier
                        if prev2 in NEGATIONS:                   # "not very good"
                            value = -value
                    elif prev in NEGATIONS:
                        value = -value                           # "not good"
                    score += value
                return "positive" if score > 0 else "negative" if score < 0 else "neutral"
            ''',
        ),
    ],
    [
        "Words with punctuation stuck to them? Ask me why `split()` isn't enough.",
        "Is your sentiment scorer calling \"not good\" positive? I'll hint at handling negation.",
        "Unsure whether to stem or lemmatise? Tell me your task and I'll suggest one.",
        "Ask me how bag of words differs from word embeddings, with a tiny example.",
    ],
)
