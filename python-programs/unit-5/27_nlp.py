"""
PyLearn - Unit V: Python Libraries
Topic 27: Natural language processing
Sub-points: NLTK, spaCy, Gensim
How to run: python 27_nlp.py   (examples whose libraries are missing print SKIP; set PYLEARN_FAST=1 to skip the slow ones)
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/5/nlp).
Install the libraries with: pip install -r ../requirements-unit5.txt
"""
import importlib.util
import os

PIP_NAMES = {'gensim': 'gensim', 'nltk': 'nltk', 'spacy': 'spacy'}
SLOW = set(['gensim', 'spacy'])


def have(*modules):
    """True if every module is installed; otherwise print how to get it and skip the example."""
    if os.environ.get("PYLEARN_FAST") == "1" and SLOW.intersection(modules):
        print("SKIP: slow example (PYLEARN_FAST=1 is set)")
        return False
    missing = [m for m in modules if importlib.util.find_spec(m) is None]
    if missing:
        print("SKIP: install with pip install " + " ".join(sorted({PIP_NAMES[m] for m in missing})))
        return False
    return True


# Example 1: Tokens, stop words, bag of words and a sentiment score
print("--- Example 1: Tokens, stop words, bag of words and a sentiment score ---")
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

# Example 2: NLTK tokenisers and stemmers (no downloads needed)
print("--- Example 2: NLTK tokenisers and stemmers (no downloads needed) ---")
if have('nltk'):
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

# Example 3: spaCy: lemmas, POS tags and named entities
print("--- Example 3: spaCy: lemmas, POS tags and named entities ---")
if have('spacy'):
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

# Example 4: Gensim Word2Vec on a tiny corpus
print("--- Example 4: Gensim Word2Vec on a tiny corpus ---")
if have('gensim'):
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
