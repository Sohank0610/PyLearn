"""
PyLearn - Unit V: Python Libraries
Topic 27: NLP - NLTK, spaCy, Gensim
How to run: python 27_nlp.py   (spaCy needs: python -m spacy download en_core_web_sm)
"""
import re
from collections import Counter
from _optional import try_import

text = "PyLearn makes learning Python easy. Students in Pune and Delhi love learning Python!"

# Example 1: tokenise + stop words + frequency in plain Python (always runs)
print("--- Example 1: plain-Python NLP ---")
tokens = re.findall(r"[a-zA-Z]+", text.lower())
stop = {"in", "and", "the", "a", "makes"}
words = [t for t in tokens if t not in stop]
print(tokens[:6])
print(Counter(words).most_common(3))

# Example 2: rule-based sentiment
print("--- Example 2: sentiment ---")
POS, NEG = {"easy", "love", "great"}, {"hard", "hate", "bad"}
def sentiment(s):
    ws = re.findall(r"[a-z]+", s.lower())
    score = sum(w in POS for w in ws) - sum(w in NEG for w in ws)
    return "positive" if score > 0 else "negative" if score < 0 else "neutral"
print(sentiment(text), "|", sentiment("Exams are hard and I hate cramming"))

nltk = try_import("nltk")
if nltk:
    print("--- Example 3: NLTK stemming ---")
    from nltk.stem import PorterStemmer
    ps = PorterStemmer()
    print([ps.stem(w) for w in ["learning", "learned", "studies", "running"]])

spacy = try_import("spacy")
if spacy:
    print("--- Example 4: spaCy NER ---")
    try:
        nlp = spacy.load("en_core_web_sm")
        print([(e.text, e.label_) for e in nlp(text).ents])
    except OSError:
        print("SKIP: run  python -m spacy download en_core_web_sm")

gensim = try_import("gensim")
if gensim:
    print("--- Example 5: Gensim Word2Vec ---")
    from gensim.models import Word2Vec
    sents = [["python", "is", "easy"], ["learning", "python", "is", "fun"], ["python", "loves", "data"]]
    m = Word2Vec(sents, vector_size=10, min_count=1, seed=1, workers=1)
    print("vector size:", len(m.wv["python"]))
