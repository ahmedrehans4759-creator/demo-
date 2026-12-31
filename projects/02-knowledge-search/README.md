# Knowledge Search API
Microsoft RAG ecosystem-inspired lexical retrieval service over a small sample corpus.

Run: `uvicorn app:app --app-dir projects/02-knowledge-search --reload`. Explore `/docs`; POST `/search` with `{"query":"how does a model use client updates","limit":5}`.
**Learning scope:** transparent keyword overlap, not vector embeddings, a vector database or an LLM. Extend by adding document ingestion, chunking, embeddings and access controls.
