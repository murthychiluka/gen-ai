Sentence Transformers in RAG (Retrieval-Augmented Generation)
1. Introduction

Sentence Transformers are an important component of a Retrieval-Augmented Generation (RAG) system.

They are primarily used to convert text into numerical vectors called embeddings, which allow a system to understand semantic similarity between documents and user queries.

Sentence Transformers is an open-source Python library that converts sentences, paragraphs, and documents into dense vector representations.

Example

Consider the following sentences:

Sentence 1: "How can I learn Python?"
Sentence 2: "What is the best way to study Python programming?"
Sentence 3: "What is the capital of India?"

A Sentence Transformer model converts these sentences into numerical vectors.

python
Sentence 1 -> [0.21, 0.45, 0.78, ...]
Sentence 2 -> [0.23, 0.43, 0.81, ...]
Sentence 3 -> [0.91, 0.12, 0.34, ...]


Sentences 1 and 2 should have relatively high semantic similarity, even though they use different words.

This is why embeddings are useful in RAG.

2. Why Do We Need Sentence Transformers in RAG?

A typical RAG pipeline contains the following stages:

text
             DOCUMENT INGESTION
                      |
                      v
          PDFs, Word Files, Websites
                      |
                      v
                TEXT CHUNKING
                      |
                      v
             SENTENCE TRANSFORMERS
                      |
                      v
              VECTOR EMBEDDINGS
                      |
                      v
                VECTOR DATABASE
                 (FAISS/Chroma)
                      |
                      |
               USER QUERY
                      |
                      v
             QUERY EMBEDDING
                      |
                      v
               SIMILARITY SEARCH
                      |
                      v
              RETRIEVED DOCUMENTS
                      |
                      v
                 LLM PROMPT
                      |
                      v
               LLM GENERATION
                      |
                      v
                FINAL ANSWER

Main Responsibility

Sentence Transformers help RAG retrieve relevant information based on meaning rather than just matching exact keywords.

3. Popular Sentence Transformer Models

Some commonly used embedding models include:

Model	Embedding Dimensions	Use Case
all-MiniLM-L6-v2	384	Lightweight and fast retrieval
all-mpnet-base-v2	768	General-purpose semantic search
multi-qa-MiniLM-L6-cos-v1	384	Question-answer retrieval
paraphrase-multilingual-MiniLM-L12-v2	384	Multilingual applications
BAAI/bge-base-en-v1.5	768	Semantic retrieval
Recommended Model for Beginners

all-MiniLM-L6-v2

Reasons:

Lightweight model.
Fast embedding generation.
Relatively low memory requirements.
Good for basic semantic search and RAG applications.
Produces 384-dimensional embeddings.

For production applications, choose a model based on retrieval quality, language requirements, latency, and hardware.

4. Implementing Sentence Transformers in Python

Let's build a simple semantic retrieval example using:

Sentence Transformers
FAISS
Python
Step 1: Install Required Libraries
bash
pip install -U sentence-transformers
pip install faiss-cpu

Step 2: Load the Embedding Model
python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


The model will be downloaded automatically when it is first loaded, if it is not already available locally.

Step 3: Prepare Document Chunks

Suppose you have three chunks extracted from a PDF.

python
documents = [
    "RAG stands for Retrieval Augmented Generation.",
    "Sentence Transformers generate embeddings from text.",
    "FAISS is a library used for efficient similarity search."
]


Each document represents a small piece of information that can be retrieved later.

Step 4: Generate Document Embeddings
python
document_embeddings = model.encode_document(
    documents,
    convert_to_numpy=True
)

print(document_embeddings.shape)

Output
text
(3, 384)


Explanation:

3 represents the number of document chunks.
384 represents the embedding dimension.
Each document chunk is represented by a 384-dimensional vector.
Step 5: Store Embeddings in FAISS

FAISS is a library used for efficient similarity search.

python
import faiss
import numpy as np

dimension = document_embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

# Normalize embeddings for cosine similarity
faiss.normalize_L2(document_embeddings)

# Store embeddings in FAISS
index.add(document_embeddings)


FAISS now contains the vector representations of the document chunks.

Note: IndexFlatIP performs exact inner-product search. When vectors are normalized, inner product is equivalent to cosine similarity.

Step 6: Convert User Query into an Embedding

Suppose the user asks:

"What is used to create text embeddings?"

python
query = "What is used to create text embeddings?"

query_embedding = model.encode_query(
    query,
    convert_to_numpy=True
)

query_embedding = np.array(
    query_embedding,
    dtype="float32"
).reshape(1, -1)

faiss.normalize_L2(query_embedding)


The user query is converted into a vector using the same embedding model.

Step 7: Retrieve Similar Documents
python
k = 2

scores, indices = index.search(
    query_embedding,
    k
)

for i in indices[0]:
    print(documents[i])

Possible Output
text
Sentence Transformers generate embeddings from text.

RAG stands for Retrieval Augmented Generation.


The retrieved document chunks can now be passed to an LLM.

5. Connecting Retrieved Documents to an LLM

This is where retrieval becomes generation.

First, combine the retrieved document chunks into a context.

python
context = "\n".join(
    documents[i] for i in indices[0]
)


Create a prompt using the retrieved context.

python
prompt = f"""
Answer the question using the context below.

Context:
{context}

Question:
{query}

Answer:
"""


You can send this prompt to an LLM such as:

GPT
Llama
Mistral
Other compatible language models

The LLM generates the final response based on the retrieved context.

RAG Workflow
text
User Question
     |
     v
Query Embedding
     |
     v
Vector Similarity Search
     |
     v
Relevant Document Chunks
     |
     v
Context + User Question
     |
     v
Large Language Model
     |
     v
Generated Answer

6. Sentence Transformers vs. LLMs

These two components have different responsibilities.

Feature	Sentence Transformers	LLM
Primary Purpose	Generate embeddings	Generate answers
Input	Text	Text and other supported modalities
Output	Numerical vectors	Natural language
Semantic Search	Yes	Not its primary role
Answer Generation	No	Yes
RAG Responsibility	Retrieval	Generation
Important Difference

Sentence Transformers do not generate the final answer.

They help find relevant information that the LLM needs to generate an accurate response.

7. Important Concepts in Sentence Transformers and RAG

When implementing production RAG applications, understand the following concepts.

1. Embedding Dimension

The number of numerical values representing each text chunk.

Example:

text
[0.21, 0.45, 0.78, ..., 0.91]


For all-MiniLM-L6-v2, the embedding dimension is 384.

2. Cosine Similarity

Cosine similarity measures how similar two embedding vectors are in direction.

Formula:

text
                 A . B
Cosine Similarity = ----------------
                    ||A|| * ||B||


A value closer to 1 generally indicates greater similarity.

3. Chunk Size

Chunk size determines how much text is converted into one embedding.

For example:

text
Original Document
       |
       v
   Text Chunk 1
   Text Chunk 2
   Text Chunk 3
       |
       v
 Embedding Generation


Choosing an appropriate chunk size improves retrieval quality.

4. Top-K Retrieval

Top-K determines how many relevant document chunks are retrieved for a query.

Example:

python
k = 5


This retrieves the five highest-scoring document chunks.

5. Reranking

Reranking reorders retrieved chunks using a more sophisticated relevance model.

A Cross-Encoder can evaluate the relationship between the user query and each retrieved document.

6. Hybrid Search

Hybrid search combines:

Keyword-based search.
Vector-based semantic search.

This can improve retrieval when exact terminology and semantic meaning are both important.

8. Sentence Transformers and Cross-Encoder

An advanced RAG architecture can use both Bi-Encoder and Cross-Encoder models.

Bi-Encoder

Sentence Transformers commonly use a Bi-Encoder architecture.

It independently converts the query and documents into embeddings.

text
User Query ------> Embedding Model
                         |
                         v
                    Query Vector

Document ----------> Embedding Model
                         |
                         v
                    Document Vector
                         |
                         v
                  Similarity Search
                         |
                         v
                  Retrieved Documents


Advantages:

Fast embedding generation.
Efficient vector search.
Suitable for large document collections.
Cross-Encoder

A Cross-Encoder evaluates the query and document together.

text
User Query + Retrieved Document
              |
              v
         Cross-Encoder
              |
              v
       Relevance Score
              |
              v
       Reranked Documents


Advantages:

More detailed query-document relevance scoring.
Useful for reranking retrieved documents.
Can improve the quality of the final context.
Combined Architecture
text
             USER QUERY
                  |
                  v
           QUERY EMBEDDING
                  |
                  v
          VECTOR SIMILARITY
                  |
                  v
          TOP-K DOCUMENTS
                  |
                  v
            CROSS-ENCODER
                  |
                  v
          RERANKED DOCUMENTS
                  |
                  v
             LLM PROMPT
                  |
                  v
             LLM RESPONSE

9. Recommended Architecture for a Practical RAG Project

The following technologies can be
