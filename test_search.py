"""Tests for the distributed search engine.  Run: python test_search.py"""
from coordinator import SearchCluster, _shard_for
from inverted_index import Shard, tokenize
from corpus import CORPUS


def test_tokenize_drops_stopwords():
    toks = tokenize("The quick brown fox is in the box")
    assert "the" not in toks and "is" not in toks and "quick" in toks


def test_single_shard_bm25_ranks_relevant_first():
    s = Shard("s")
    s.add_document("a", "cats", "cats cats cats love milk")
    s.add_document("b", "dogs", "dogs run in the park")
    res = s.search("cats", top_k=2)
    assert res[0][0] == "a"


def test_documents_spread_across_shards():
    c = SearchCluster(num_shards=4)
    c.index_many(CORPUS)
    counts = c.stats()
    assert sum(counts.values()) == len(CORPUS)
    assert sum(1 for v in counts.values() if v > 0) >= 2  # actually distributed


def test_query_finds_expected_doc():
    c = SearchCluster(num_shards=4)
    c.index_many(CORPUS)
    res = c.search("consistent hashing ring", top_k=3)
    ids = [r[0] for r in res]
    assert "d2" in ids  # the consistent-hashing doc


def test_optimization_query():
    c = SearchCluster(num_shards=4)
    c.index_many(CORPUS)
    res = c.search("linear programming optimization", top_k=2)
    assert res and res[0][0] == "d8"


def test_top_k_respected():
    c = SearchCluster(num_shards=4)
    c.index_many(CORPUS)
    res = c.search("distributed system node replication", top_k=3)
    assert len(res) <= 3


def test_no_match_returns_empty():
    c = SearchCluster(num_shards=2)
    c.index_many(CORPUS)
    assert c.search("xylophone zebra quokka") == []


def test_shard_assignment_deterministic():
    assert _shard_for("d1", 4) == _shard_for("d1", 4)


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn(); print(f"PASS {fn.__name__}")
    print(f"\n{len(fns)} tests passed.")
