# Day 9 - Text Splitting and Embeddings

## Chunk size comparison

| Chunk size | Overlap | Number of chunks | Average length |
|---|---|---|---|
| 300 | 50 | 9 | 191 |
| 1000 | 200 | 2 | 844 |
| 2000 | 200 | 2 | 844 |

## My choice

I chose chunk_size=300 and chunk_overlap=50.
My notes are small, so 1000 put almost the whole document in one chunk.
With 300, I got 9 smaller chunks, which will help search find the exact part later.
The first chunk ended with a full stop, so the sentence was not cut in the middle.

## Embeddings

I embedded 6 sentences. Vector shape was (6, 384).
Each sentence became 384 numbers.

Cosine similarity with "AI helps computers learn from data":
- Machine learning sentence: 0.775
- Neural networks sentence: 0.802
- Rice and dal sentence: 0.446
- Cricket sentence: 0.499
- Rain sentence: 0.400

Similar sentences got higher scores. Unrelated sentences got lower scores.

## Problem I solved

Windows blocked torch on my laptop, so HuggingFaceEmbeddings did not work.
I switched to FastEmbed with BAAI/bge-small-en-v1.5 and it worked.

## Added

- load_all() in Studybuddy/loaders.py
- split_docs() and get_embeddings() in Studybuddy/kb.py
