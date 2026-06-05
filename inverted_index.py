"""
Inverted index + BM25 ranking for a single shard.

An inverted index maps each term -> list of (doc_id, term_frequency). At query
time we score documents with BM25, the standard ranking function used by
Lucene/Elasticsearch. Each shard scores only the documents it owns; the
coordinator merges per-shard results into a global top-K.
"""

import math
import re
from collections import defaultdict
from typing import Dict, List, Tuple

_TOKEN = re.compile(r"[a-z0-9]+")
_STOP = {"the", "a", "an", "and", "or", "of", "to", "in", "is", "for",
         "on", "with", "as", "by", "at", "it", "this", "that", "are", "be"}


def tokenize(text: str) -> List[str]:
    return [t for t in _TOKEN.findall(text.lower()) if t not in _STOP]


class Shard:
    """Holds a subset of documents and supports BM25 search over them."""

    def __init__(self, shard_id: str, k1: float = 1.5, b: float = 0.75):
        self.shard_id = shard_id
        self.k1, self.b = k1, b
        self.postings: Dict[str, List[Tuple[str, int]]] = defaultdict(list)
        self.doc_len: Dict[str, int] = {}
        self.doc_title: Dict[str, str] = {}
        self.N = 0
        self.avgdl = 0.0

    def add_document(self, doc_id: str, title: str, text: str) -> None:
        tokens = tokenize(title + " " + text)
        tf = defaultdict(int)
        for tok in tokens:
            tf[tok] += 1
        for term, freq in tf.items():
            self.postings[term].append((doc_id, freq))
        self.doc_len[doc_id] = len(tokens)
        self.doc_title[doc_id] = title
        self._refresh_stats()

    def _refresh_stats(self):
        self.N = len(self.doc_len)
        self.avgdl = (sum(self.doc_len.values()) / self.N) if self.N else 0.0

    def _idf(self, term: str) -> float:
        df = len(self.postings.get(term, []))
        if df == 0:
            return 0.0
        # BM25 idf with +1 smoothing so it stays non-negative
        return math.log(1 + (self.N - df + 0.5) / (df + 0.5))

    def search(self, query: str, top_k: int = 10) -> List[Tuple[str, float, str]]:
        terms = tokenize(query)
        scores: Dict[str, float] = defaultdict(float)
        for term in terms:
            idf = self._idf(term)
            if idf == 0.0:
                continue
            for doc_id, freq in self.postings.get(term, []):
                dl = self.doc_len[doc_id]
                denom = freq + self.k1 * (1 - self.b + self.b * dl / self.avgdl)
                scores[doc_id] += idf * (freq * (self.k1 + 1)) / denom
        ranked = sorted(scores.items(), key=lambda x: -x[1])[:top_k]
        return [(doc_id, score, self.doc_title[doc_id]) for doc_id, score in ranked]
