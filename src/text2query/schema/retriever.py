"""Select the tables relevant to a question (for large schemas).

TODO(S3-T05): rank tables by keyword/BM25 overlap with names, columns, comments.
TODO(S3-T05): add FK neighbours of the selected tables.
TODO(S3-T05, optional): embeddings-based ranking; compare against keyword ranking with evals.
"""
