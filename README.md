# Distributed Search Engine

A sharded full-text search engine with an inverted index and BM25 ranking,
queried via scatter-gather across shards — the model behind Elasticsearch/Lucene.

## What it demonstrates (maps to the JD)
- **Index and query systems that are scalable** — the second half of the storage/index/query JD bullet.
- **Inverted index** construction with tokenization + stopword removal.
- **BM25 ranking** (term frequency + inverse document frequency), the industry-standard relevance function.
- **Scatter-gather query execution**: a coordinator fans a query to all shards in parallel (thread pool), each returns its local top-K, results are merged into a global top-K.
- **Document-partitioned sharding** by hashing the doc id.

## Files
| File | Role |
|------|------|
| `inverted_index.py` | Per-shard inverted index + BM25 scoring |
| `coordinator.py` | Sharding + parallel scatter-gather merge |
| `corpus.py` | Built-in sample corpus (no downloads) |
| `demo.py` | Runs several queries and shows ranked results |
| `test_search.py` | 8 tests |

## Run
```bash
python demo.py
python test_search.py
```

## How to make it "real" (talking points)
Swap `corpus.py` for a Wikipedia dump (one `(id, title, body)` per article) to
scale to millions of docs. The known simplification is **per-shard IDF**; the
merge step is exactly where you'd add a two-phase `dfs_query_then_fetch` to
make IDF global. Next steps: phrase/positional queries, query-time caching,
replica shards for availability, and a compressed on-disk postings format.
