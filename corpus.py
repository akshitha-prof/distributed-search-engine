"""A small built-in corpus so the demo runs with zero downloads.
Swap this for a Wikipedia dump (one (id, title, body) per article) to scale up.
"""

CORPUS = [
    ("d1", "Distributed Systems Basics",
     "A distributed system spreads computation and storage across many "
     "machines connected by a network to achieve scalability and fault "
     "tolerance. Consensus and replication are central problems."),
    ("d2", "Consistent Hashing",
     "Consistent hashing maps keys onto a ring so that adding or removing a "
     "node only relocates a small fraction of keys. It powers distributed "
     "caches and key value stores like Dynamo and Cassandra."),
    ("d3", "The Raft Consensus Algorithm",
     "Raft is a consensus algorithm for managing a replicated log. It elects "
     "a leader that accepts client writes and replicates them to follower "
     "nodes, providing strong consistency and fault tolerance."),
    ("d4", "Inverted Index and Search",
     "A search engine builds an inverted index mapping each term to the "
     "documents containing it. Ranking functions such as BM25 score documents "
     "by term frequency and inverse document frequency."),
    ("d5", "MapReduce for Big Data",
     "MapReduce is a programming model for processing large datasets across a "
     "cluster. A map phase emits key value pairs and a reduce phase aggregates "
     "them, enabling scalable batch computation."),
    ("d6", "Quorum Reads and Writes",
     "Quorum based replication lets you tune consistency. With N replicas, "
     "requiring W write acks and R read responses where R plus W exceeds N "
     "guarantees you always read your latest write."),
    ("d7", "Caching Strategies",
     "Caching stores frequently accessed data in fast memory to reduce "
     "latency. Distributed caches shard entries across nodes, often using "
     "consistent hashing to balance load."),
    ("d8", "Linear Programming",
     "Linear programming optimizes a linear objective subject to linear "
     "constraints. It is widely used for resource allocation, scheduling, and "
     "supply chain optimization problems."),
    ("d9", "Recommendation Systems",
     "Recommendation systems predict user preferences. Collaborative filtering "
     "and matrix factorization learn latent factors for users and items to "
     "predict ratings and rank candidates."),
    ("d10", "Fault Tolerance Patterns",
     "Fault tolerant systems use replication, retries, timeouts, and hinted "
     "handoff so that the failure of individual nodes does not cause data "
     "loss or downtime for clients."),
    ("d11", "Sharding Databases",
     "Sharding partitions a database horizontally across nodes so each shard "
     "holds a subset of rows. It improves write throughput and storage "
     "capacity for large scale applications."),
    ("d12", "Vector Clocks",
     "Vector clocks capture causal ordering between events in a distributed "
     "system, helping detect concurrent updates that conflict and need "
     "reconciliation in eventually consistent stores."),
]
