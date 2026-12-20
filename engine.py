import math, re, statistics
from collections import Counter

def words(s):
    return re.findall(r"[a-z0-9]+", s.lower())

def analyze(x):
    rows = []
    def emit(label, score, evidence):
        if not math.isfinite(score) or not 0 <= score <= 100:
            raise ValueError("Invalid score")
        rows.append(dict(label=str(label), score=round(score, 2), evidence=evidence))

    docs = {k:Counter(words(v)) for k,v in x["clauses"].items()}
    avg = statistics.mean(c.total() for c in docs.values())
    scores = {}
    for k,c in docs.items():
        score = 0
        for w in set(words(x["query"])):
            df = sum(w in doc for doc in docs.values())
            if c[w]:
                score += math.log(1+(len(docs)-df+.5)/(df+.5))*2.5*c[w]/(c[w]+1.5*(.25+.75*c.total()/avg))
        scores[k] = score
    if not max(scores.values()):
        raise ValueError("No matching clause")
    for k,s in scores.items():
        emit(k,100*(s/max(scores.values())),x["clauses"][k])

    if not rows:
        raise ValueError("Supply at least one record")
    return sorted(rows, key=lambda r: -r["score"])
