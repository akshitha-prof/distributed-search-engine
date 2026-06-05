"""
Search coordinator.

Documents are partitioned across shards by hashing the doc id (document-
partitioned index, like Elasticsearch). A query is *scattered* to every shard
in parallel; each returns its local top-K; the coordinator *gathers* and
merges them into the global top-K.

Global IDF caveat: each shard computes IDF over its own docs. For a teaching
project that's fine and is exactly what early Elasticsearch did by default
(`dfs_query_then_fetch` exists precisely to make IDF global when needed). The
merge step here is where you'd add that two-phase refinement.
"""

import hashlib
from concurrent.futures import ThreadPoolExecutor
from typing import List, Tuple

from inverted_index import Shard


def _shard_for(doc_id: str, num_shards: int) -> int:
    return int(hashlib.md5(doc_id.encode()).hexdigest(), 16) % num_shards


class SearchCluster:
    def __init__(self, num_shards: int = 4):
        self.num_shards = num_shards
        self.shards = [Shard(f"shard-{i}") for i in range(num_shards)]
        self._pool = ThreadPoolExecutor(max_workers=num_shards)

    def index(self, doc_id: str, title: str, text: str) -> None:
        self.shards[_shard_for(doc_id, self.num_shards)].add_document(
            doc_id, title, text)

    def index_many(self, docs: List[Tuple[str, str, str]]) -> None:
        for doc_id, title, text in docs:
            self.index(doc_id, title, text)

    def search(self, query: str, top_k: int = 10) -> List[Tuple[str, float, str]]:
        # scatter: ask every shard for its local top_k in parallel
        futures = [self._pool.submit(s.search, query, top_k) for s in self.shards]
        merged: List[Tuple[str, float, str]] = []
        for f in futures:
            merged.extend(f.result())
        # gather: global top_k by score
        merged.sort(key=lambda x: -x[1])
        return merged[:top_k]

    def stats(self):
        return {s.shard_id: s.N for s in self.shards}
