import math, re
from collections import Counter


def tokenize(s):
    return re.findall(r"\w+", s.lower())


class Retriever:
    def __init__(self, chunks):
        self.chunks = chunks
        self.tokens = [Counter(tokenize(c["text"])) for c in chunks]
        self.df = Counter()
        for t in self.tokens:
            self.df.update(t.keys())

    def search(self, query, k=10, allowed_acls=None, min_score=1.0, with_scores=False):
        q = tokenize(query)
        n = len(self.chunks)
        scored = []
        for i, t in enumerate(self.tokens):
            if allowed_acls is not None and self.chunks[i].get("acl", "public") not in allowed_acls:
                continue
            s = sum(t[w] * math.log(1 + n / (1 + self.df[w])) for w in q if w in t)
            if s > min_score:
                scored.append((s, self.chunks[i]))
        scored.sort(key=lambda x: -x[0])
        result = scored[:k]
        if with_scores:
            return result
        return [c for _, c in result]