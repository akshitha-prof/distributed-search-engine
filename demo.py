"""
Demo of the distributed search engine.  Run:  python demo.py
"""
from coordinator import SearchCluster
from corpus import CORPUS


def hr(title):
    print("\n" + "=" * 64 + f"\n  {title}\n" + "=" * 64)


def main():
    cluster = SearchCluster(num_shards=4)
    cluster.index_many(CORPUS)

    hr("Documents distributed across 4 shards")
    for shard, count in cluster.stats().items():
        print(f"  {shard}: {count} docs")
    print(f"  total indexed: {sum(cluster.stats().values())}")

    for q in ["consistent hashing fault tolerance",
              "quorum replication consistency",
              "optimization linear programming",
              "predict user ratings"]:
        hr(f"Query: {q!r}")
        results = cluster.search(q, top_k=3)
        if not results:
            print("  (no matches)")
        for rank, (doc_id, score, title) in enumerate(results, 1):
            print(f"  {rank}. [{score:5.2f}] {doc_id}: {title}")


if __name__ == "__main__":
    main()
