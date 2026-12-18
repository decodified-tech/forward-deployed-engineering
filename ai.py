"""Two small, inspectable NLP projects. Run with python3 ai.py."""
import math
import re
from collections import Counter

TRAIN = [
    ("billing", "charged twice invoice payment"),
    ("billing", "wrong payment invoice"),
    ("shipping", "late parcel tracking"),
    ("shipping", "missing parcel delivery tracking"),
]
DOCS = {
    "20L": "day pack city commute lightweight",
    "30L": "trail pack hiking rain cover",
    "60L": "expedition pack camping tent straps",
}


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def route(message, training=TRAIN):
    """Multinomial naive Bayes, equal class priors and add-one smoothing."""
    counts = {}
    for label, example in training:
        counts.setdefault(label, Counter()).update(words(example))
    vocab = set().union(*counts.values())
    known = [word for word in words(message) if word in vocab]
    if not known:
        return "review"
    scores = {}
    for label, freq in counts.items():
        denominator = sum(freq.values()) + len(vocab)
        scores[label] = sum(math.log((freq[w] + 1) / denominator) for w in known)
    winners = [key for key in scores if math.isclose(scores[key], max(scores.values()))]
    return winners[0] if len(winners) == 1 else "review"


def search(query, selected=None):
    """Rank by TF-IDF cosine similarity with an optional exact variant constraint."""
    corpus = {key: words(value) for key, value in DOCS.items()}
    weight = {w: math.log(len(corpus) / sum(w in d for d in corpus.values()))
              for w in set().union(*corpus.values())}

    def unit(tokens):
        vector = {w: n * weight.get(w, 0) for w, n in Counter(tokens).items()}
        norm = math.sqrt(sum(x*x for x in vector.values()))
        return {w: x/norm for w, x in vector.items()} if norm else {}

    q = unit(words(query))
    ranking = []
    for key, tokens in corpus.items():
        if selected is not None and key != selected:
            continue
        score = sum(q.get(w, 0) * value for w, value in unit(tokens).items())
        if score > 0:
            ranking.append((round(score, 4), key))
    return sorted(ranking, reverse=True)


if __name__ == "__main__":
    for text in ("invoice charged", "parcel tracking", "hello", "not charged"):
        print(text, "->", route(text))
    for variant in (None, "20L"):
        print("rain cover", variant, search("rain cover", variant))
