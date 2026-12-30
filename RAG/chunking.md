# Chunking in RAG (Retrieval-Augmented Generation)

## 1. What is Chunking?

Chunking is an important step in the RAG (Retrieval-Augmented Generation) ingestion pipeline.

**Chunking means splitting a large document into smaller pieces of text so that an LLM can retrieve and understand relevant information efficiently.**

### Example

Suppose we have a 100-page PDF containing information about AWS, Kubernetes, Docker, and Terraform.

If a user asks:

"What is the difference between Kubernetes Deployment and StatefulSet?"

Instead of sending the entire 100-page document to the LLM, we split the document into smaller pieces called chunks.

```text
Original Document (100 Pages)
           |
           v
        Chunking
           |
     +-----+-----+
     |     |     |
     v     v     v
  Chunk1 Chunk2 Chunk3
     |     |     |
     v     v     v
  Chunk4 Chunk5 Chunk6
           |
           v
    Generate Embeddings
           |
           v
      Vector Database
```

When the user asks a question, the retrieval pipeline searches for relevant chunks instead of searching the entire document.

---

## 2. Why Do We Need Chunking?

Without chunking:

- Large documents consume more tokens.
- Relevant information becomes difficult to identify.
- Processing costs may increase.
- Documents might exceed the LLM context window.
- Retrieval may become less efficient.

With chunking:

- Documents are divided into manageable pieces.
- Relevant information can be retrieved independently.
- Embedding generation becomes manageable.
- Only relevant context needs to be passed to the LLM.

---

## 3. Different Types of Chunking Methods

### 3.1 Fixed-Size Chunking

This is the simplest chunking method.

We split documents based on a predefined number of characters or tokens.

Example:

Suppose a document contains 1,000 words.

Configuration:

- Chunk size = 200 words.
- Overlap = 20 words.

```text
Document: 1000 Words

Chunk 1: Words 1-200
Chunk 2: Words 181-380
Chunk 3: Words 361-560
Chunk 4: Words 541-740
Chunk 5: Words 721-920
Chunk 6: Words 901-1000
```

Notice that 20 words are repeated between consecutive chunks.

This is called chunk overlap.

**Advantages:**
- Easy to implement.
- Fast processing.
- Predictable chunk sizes.

**Disadvantages:**
- Can split sentences or paragraphs.
- May lose contextual meaning.

**Use case:** Simple documents and initial RAG experiments.

### 3.2 Recursive Character Text Splitting

This is one of the commonly used approaches in LangChain.

Instead of splitting text blindly, it tries different separators in a particular order.

Example:

```text
1. Paragraph separator (\n\n)
2. Line separator (\n)
3. Space (" ")
4. Character
```

It first tries to split by paragraphs.

If a paragraph is too large, it tries line breaks, then spaces, and finally individual characters.

Example:

```text
Original Document
       |
       v
Split by paragraphs
       |
       v
Are chunks within size limit?
       |
   +---+---+
   |       |
  Yes      No
   |       |
   v       v
 Keep   Split by lines
             |
             v
         Split by words
```

**Advantages:**
- Tries to preserve semantic structure.
- Reduces unnecessary sentence splitting.
- Useful for general-purpose documents.

**Disadvantages:**
- Does not guarantee perfect semantic boundaries.
- Uses separators rather than actual understanding of meaning.

**Use case:** PDFs, text documents, and general-purpose RAG applications.

### 3.3 Semantic Chunking

Semantic chunking splits documents based on the meaning of the content rather than a fixed number of characters.

It uses embeddings to understand semantic similarity between sentences.

Example:

```text
Sentence 1: Kubernetes is a container orchestration platform.

Sentence 2: Kubernetes manages container deployment.

Sentence 3: Terraform is an Infrastructure as Code tool.

Sentence 4: Terraform provisions AWS resources.
```

Sentences 1 and 2 are related.

Sentences 3 and 4 are related.

Therefore, semantic chunking may create:

```text
Chunk 1:
Kubernetes is a container orchestration platform.
Kubernetes manages container deployment.

Chunk 2:
Terraform is an Infrastructure as Code tool.
Terraform provisions AWS resources.
```

**Advantages:**
- Preserves related information.
- Can improve retrieval quality.
- Useful for documents with varying topic boundaries.

**Disadvantages:**
- Requires embedding calculations.
- More computationally expensive.
- Requires threshold tuning.

**Use case:** Complex documents where topic changes are important.

### 3.4 Sentence-Based Chunking

Documents are split based on sentence boundaries.

Example:

```text
Chunk 1:
Sentence 1
Sentence 2
Sentence 3

Chunk 2:
Sentence 4
Sentence 5
Sentence 6
```

It tries to avoid breaking sentences in the middle.

**Advantages:**
- Preserves complete sentences.
- Easy to understand.
- Useful for sentence-oriented content.

**Disadvantages:**
- Chunks may become too large or too small.
- Does not necessarily preserve the overall topic.

**Use case:** Articles, blogs, and conversational content.

### 3.5 Document Structure-Based Chunking

This method uses the existing document structure.

Example:

```text
Chapter 1: Introduction
    Section 1.1: What is AWS?
    Section 1.2: AWS Services

Chapter 2: Kubernetes
    Section 2.1: Pods
    Section 2.2: Deployments
```

We create chunks based on headings and sections.

Example:

```text
Chunk 1:
Chapter 1 - Introduction
Section 1.1 - What is AWS?

Chunk 2:
Chapter 1 - Introduction
Section 1.2 - AWS Services

Chunk 3:
Chapter 2 - Kubernetes
Section 2.1 - Pods
```

**Advantages:**
- Preserves document hierarchy.
- Maintains topic context.
- Useful for technical documentation and books.

**Disadvantages:**
- Requires well-structured source documents.
- Complex documents may need special parsing.

**Use case:** PDFs, Markdown, HTML, technical manuals, and books.

### 3.6 Agentic Chunking

This is an advanced approach.

An LLM or agent analyzes the document and decides how to divide it into meaningful chunks.

Instead of relying only on predefined separators, the model considers the content and its relationships.

```text
Document
   |
   v
LLM analyzes content
   |
   v
Identifies topics and sections
   |
   v
Creates meaningful chunks
   |
   v
Stores chunks for retrieval
```

**Advantages:**
- Can preserve complex context.
- Can handle irregular document structures.
- Uses intelligent content analysis.

**Disadvantages:**
- More expensive.
- Slower than simple chunking.
- Results can vary depending on the model and prompts.

**Use case:** Complex knowledge bases and advanced RAG applications.

---

## 4. Comparison of Chunking Methods

| Method | Splitting Approach | Complexity |
|---|---|---|
| Fixed-size | Fixed characters/tokens | Low |
| Recursive | Separators and hierarchy | Low–Medium |
| Semantic | Meaning and embeddings | High |
| Sentence-based | Sentence boundaries | Low |
| Structure-based | Headings and sections | Medium |
| Agentic | LLM-driven decisions | High |

---

## 5. What is Chunk Size?

Chunk size defines how much text goes into each chunk.

Example:

```python
chunk_size = 500
chunk_overlap = 50
```

This means:

- Each chunk aims to contain 500 characters when using a character-based splitter.
- Approximately 50 characters overlap with the previous chunk.

**Important:** Chunk size can be measured in characters or tokens depending on the splitter configuration. Characters and tokens are not the same.

### What happens if chunk size is too small?

- Context may be lost.
- Related information may be separated.
- Retrieval may return incomplete answers.

### What happens if chunk size is too large?

- More irrelevant information may be retrieved.
- More tokens are passed to the LLM.
- Retrieval precision may decrease.

---

## 6. What is Chunk Overlap?

Chunk overlap means repeating a small portion of text between consecutive chunks.

Why do we need it?

Imagine splitting this paragraph:

```text
Kubernetes is a container orchestration platform.
It manages containers across multiple nodes.
It provides scaling and self-healing capabilities.
```

Without overlap:

```text
Chunk 1:
Kubernetes is a container orchestration platform.

Chunk 2:
It manages containers across multiple nodes.
It provides scaling and self-healing capabilities.
```

With overlap, some text from the previous chunk is retained in the next chunk.

This helps preserve context when an important explanation crosses a chunk boundary.

However, too much overlap increases storage and retrieval duplication.

---

## 7. Practical LangChain Example

Let's implement recursive character chunking using LangChain.

### Installation

```bash
uv pip install langchain-text-splitters
```

### Python Code

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Kubernetes is a container orchestration platform.
It manages containers across multiple nodes.

Terraform is an Infrastructure as Code tool.
It helps provision AWS infrastructure.
"""

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20,
    separators=["\n\n", "\n", " ", ""]
)

chunks = text_splitter.split_text(text)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:")
    print(chunk)
    print("----------------")
```

### Understanding the Code

| Parameter | Meaning |
|---|---|
| chunk_size | Maximum target chunk size |
| chunk_overlap | Amount of repeated text |
| separators | Order of preferred splitting boundaries |
| split_text() | Splits input text into chunks |

Note: The RecursiveCharacterTextSplitter uses character-based sizing by default. A token-based length function can also be configured.

---

## 8. Where Does Chunking Happen in RAG?

Chunking happens during the ingestion pipeline.

### Ingestion Pipeline

```text
Document (PDF / DOCX / TXT)
             |
             v
       Document Loader
             |
             v
        Text Extraction
             |
             v
          Chunking
             |
             v
       Generate Embeddings
             |
             v
       Vector Database
```

### Retrieval Pipeline

```text
        User Question
             |
             v
       Generate Query
         Embedding
             |
             v
      Similarity Search
             |
             v
      Retrieve Relevant
           Chunks
             |
             v
      Pass Context to LLM
             |
             v
        Generate Answer
```

Remember:

- Document Loader extracts content.
- Chunking divides content into smaller pieces.
- Embedding converts chunks into numerical vectors.
- Vector Database stores vectors and associated text.
- Retrieval finds relevant chunks.

---

## 9. Interview Questions

### Q1. What is chunking in RAG?

Chunking is the process of dividing large documents into smaller text segments to improve retrieval efficiency and provide relevant context to the LLM.

### Q2. Why do we need chunking?

To reduce the amount of text processed during retrieval, improve relevance, and manage context-window limitations.

### Q3. What is the difference between fixed and semantic chunking?

Fixed chunking splits based on predefined sizes, whereas semantic chunking uses meaning and semantic similarity to determine boundaries.

### Q4. What is recursive character splitting?

It attempts to split text using a hierarchy of separators such as paragraphs, lines, spaces, and characters.

### Q5. What is chunk overlap?

It is the repeated text shared between consecutive chunks to reduce loss of context at boundaries.

### Q6. Which chunking method is best?

There is no universally best method. Recursive splitting is a good starting point for general documents, while semantic and structure-based chunking can be useful for more complex knowledge bases.

### Q7. Does chunking happen before or after embedding?

Chunking happens before embedding generation in the standard RAG ingestion pipeline.

### Q8. Does each chunk get its own embedding?

Typically, yes. Each chunk is converted into an embedding vector and stored with its associated text and metadata.

---

## 10. Key Takeaways

- Chunking is part of the RAG ingestion pipeline.
- It divides large documents into smaller pieces.
- Fixed-size chunking is simple and predictable.
- Recursive chunking tries to preserve text structure.
- Semantic chunking considers meaning.
- Sentence-based chunking respects sentence boundaries.
- Structure-based chunking follows headings and sections.
- Agentic chunking uses an LLM to make splitting decisions.
- Chunk size and overlap influence retrieval quality.

### My Learning Recommendation

Start with `RecursiveCharacterTextSplitter` in LangChain.

Once you understand how chunk size and overlap affect retrieval, experiment with semantic chunking and compare the results using actual RAG questions.

**Remember: Good chunking leads to better retrieval, and better retrieval helps the LLM generate more accurate answers.**
