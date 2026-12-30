# RAG – Document Loaders, Text Splitters & YouTube Transcript Extraction

## 1. Introduction

RAG stands for **Retrieval-Augmented Generation**.

RAG allows an LLM to answer questions using external data sources such as:

- PDF documents
- Word documents
- Text files
- CSV files
- Websites
- YouTube video transcripts
- Databases

Before an LLM can use this information, we need to extract, process, and store it.

This process is called the **RAG Ingestion Pipeline**.

---

## 2. What is a Document Loader?

A **Document Loader** is a component that reads information from different data sources and converts it into a standard format that can be processed by LangChain.

### Why do we need Document Loaders?

Suppose we have 100 PDF files containing company information.

We want to build an AI chatbot that answers questions based on those PDF files.

The LLM cannot automatically access our local PDF files.

We need a mechanism to:

1. Connect to different data sources.
2. Read the content.
3. Extract text.
4. Convert the extracted content into a standard document format.

Document Loaders perform this job.

### Different types of Document Loaders

| Document Loader | Data Source |
|---|---|
| PyPDFLoader | PDF files |
| TextLoader | Text files |
| CSVLoader | CSV files |
| WebBaseLoader | Websites |
| DirectoryLoader | Multiple files in a directory |
| UnstructuredWordDocumentLoader | Word documents |
| YoutubeLoader | YouTube transcripts |

### Example: PDF Document Loader

Install required packages:

```bash
uv pip install langchain-community pypdf
```

Python code:

```python
from langchain_community.document_loaders import PyPDFLoader

# Load PDF document
loader = PyPDFLoader("company.pdf")

# Extract content
documents = loader.load()

# Display extracted content
for doc in documents:
    print(doc.page_content)
    print(doc.metadata)
```

### Understanding the output

LangChain generally returns a list of Document objects.

Each Document contains two important fields:

```python
Document(
    page_content="Our company provides cloud services...",
    metadata={
        "source": "company.pdf",
        "page": 0
    }
)
```

**page_content:**
- Contains the actual extracted text.

**metadata:**
- Contains additional information.
- Example: source filename and page number.

Metadata helps identify the original source of retrieved information.

---

## 3. What is a Text Splitter?

A **Text Splitter** divides large documents into smaller pieces called chunks.

### Why do we need Text Splitters?

Suppose we have a 500-page PDF document.

Passing the entire document directly to an embedding model is not practical.

Instead, we divide the document into smaller chunks.

Benefits:

1. Better information retrieval.
2. Manageable text sizes.
3. Reduced processing requirements.
4. Better contextual relevance during retrieval.

### Example

Original document:

```text
RAG is Retrieval-Augmented Generation.
It combines information retrieval with LLMs.
It helps LLMs answer questions using external knowledge.
```

After splitting:

```text
Chunk 1:
RAG is Retrieval-Augmented Generation.

Chunk 2:
It combines information retrieval with LLMs.

Chunk 3:
It helps LLMs answer questions using external knowledge.
```

### Important Text Splitter parameters

| Parameter | Meaning |
|---|---|
| chunk_size | Maximum size of each chunk |
| chunk_overlap | Number of overlapping characters between chunks |

Example:

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

print("Total chunks:", len(chunks))

for chunk in chunks:
    print(chunk.page_content)
```

**Understanding chunk_size and chunk_overlap:**

- chunk_size = 500 characters.
- chunk_overlap = 50 characters.

Overlap helps preserve context between consecutive chunks.

For example:

```text
Chunk 1: Characters 1–500
Chunk 2: Characters 451–950
Chunk 3: Characters 901–1400
```

The overlapping content helps avoid losing context at chunk boundaries.

### Different types of Text Splitters

| Text Splitter | Purpose |
|---|---|
| RecursiveCharacterTextSplitter | Splits text recursively using separators |
| CharacterTextSplitter | Splits text using a specified separator |
| TokenTextSplitter | Splits text based on tokens |
| MarkdownHeaderTextSplitter | Splits Markdown based on headings |
| HTMLHeaderTextSplitter | Splits HTML based on headings |

**Recommendation:** RecursiveCharacterTextSplitter is a good general-purpose starting point.

---

## 4. YouTube Transcript Extraction in RAG

We can also use YouTube videos as data sources for RAG applications.

### Real-world scenario

Suppose we have a one-hour YouTube tutorial about LangGraph.

Instead of watching the entire video again, we want to build an AI chatbot that answers questions based on that video.

Example questions:

- What is LangGraph?
- What is the difference between an Agent and a Workflow?
- How does StateGraph work?

We can achieve this by extracting the YouTube transcript.

### YouTube to RAG Architecture

```text
YouTube Video URL
        |
        v
YouTube Transcript Loader
        |
        v
Transcript Extraction
        |
        v
Text Splitter
        |
        v
Embedding Model
        |
        v
Vector Database
        |
        v
Retriever
        |
        v
LLM
        |
        v
Answer to User
```

### Step 1: Install required packages

```bash
uv pip install langchain-community youtube-transcript-api
```

### Step 2: Extract YouTube transcript

Create a Python file called `youtube_loader.py`.

```python
from langchain_community.document_loaders import YoutubeLoader

# YouTube video URL
youtube_url = "https://www.youtube.com/watch?v=VIDEO_ID"

# Create YouTube loader
loader = YoutubeLoader.from_youtube_url(
    youtube_url,
    add_video_info=False,
    language=["en"]
)

# Extract transcript
documents = loader.load()

# Display transcript
for doc in documents:
    print(doc.page_content)
    print(doc.metadata)
```

Replace VIDEO_ID with the actual YouTube video ID.

For example:

```text
https://www.youtube.com/watch?v=abcdefghijk
```

The video ID is:

```text
abcdefghijk
```

### Step 3: Split the extracted transcript

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

print("Total chunks:", len(chunks))

for chunk in chunks:
    print(chunk.page_content)
```

Now the YouTube transcript is divided into smaller chunks.

### Important points about YouTube extraction

**Does YouTube Loader download the entire video?**

No. It normally extracts available captions or transcript text, not the video itself.

**What if captions are unavailable?**

Transcript extraction may fail if captions are unavailable or inaccessible.

In that situation, we can use an audio transcription model such as Whisper, provided we have access to the video's audio.

**Can we extract transcripts in different languages?**

Yes, if suitable captions are available. We can specify the language in the loader configuration.

---

## 5. What are Embeddings?

An embedding model converts text into numerical vectors.

For example:

```text
Input:
"What is RAG?"
       |
       v
Embedding Model
       |
       v
[0.12, 0.45, 0.78, 0.21, ...]
```

These numerical representations help computers identify semantic similarity between different pieces of text.

For example:

- What is RAG?
- Explain Retrieval-Augmented Generation.

Although the wording is different, both questions have similar meanings.

Embeddings help identify this similarity.

---

## 6. What is a Vector Database?

A Vector Database stores numerical embeddings along with associated text and metadata.

Examples:

- FAISS
- Chroma
- Pinecone
- Milvus
- Weaviate

### Why do we need a Vector Database?

Suppose we have 10,000 document chunks.

When a user asks a question, we need to find the chunks that are most relevant to that question.

A Vector Database helps perform similarity searches to retrieve relevant chunks.

Example:

```text
User Question:
"What is LangGraph?"
        |
        v
Convert Question into Embedding
        |
        v
Search Vector Database
        |
        v
Retrieve Relevant Chunks
        |
        v
Pass Context to LLM
        |
        v
Generate Answer
```

---

## 7. Practical Example: Store YouTube Transcript in FAISS

Install the additional packages:

```bash
uv pip install langchain-text-splitters langchain-huggingface sentence-transformers faiss-cpu
```

Python code:

```python
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Generate embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Store transcript chunks in FAISS
vectorstore = FAISS.from_documents(
    chunks,
    embeddings
)

print("YouTube transcript stored successfully!")
```

Now the YouTube transcript chunks have been converted into embeddings and stored in FAISS.

---

## 8. RAG Ingestion Pipeline vs Retrieval Pipeline

RAG has two major pipelines.

### A. Ingestion Pipeline

This pipeline prepares and stores the external knowledge.

```text
Data Sources
     |
     v
Document Loader
     |
     v
Text Splitter
     |
     v
Embedding Model
     |
     v
Vector Database
```

This is generally performed before users start asking questions.

### B. Retrieval Pipeline

This pipeline retrieves relevant information when a user asks a question.

```text
User Question
     |
     v
Convert Question into Embedding
     |
     v
Search Vector Database
     |
     v
Retrieve Relevant Chunks
     |
     v
Pass Context + Question to LLM
     |
     v
Generate Answer
```

### Difference between both pipelines

| Ingestion Pipeline | Retrieval Pipeline |
|---|---|
| Processes source documents | Processes user questions |
| Extracts and splits text | Searches relevant chunks |
| Generates document embeddings | Generates query embeddings |
| Stores embeddings | Retrieves relevant information |
| Runs when data is added or updated | Runs whenever a user asks a question |

---

## 9. Important Interview Questions

**Q1. What is a Document Loader?**

A Document Loader extracts information from different data sources and converts it into LangChain Document objects.

**Q2. Why do we need a Text Splitter?**

To divide large documents into smaller chunks so they can be processed and retrieved efficiently.

**Q3. What is chunk overlap?**

It is the shared text between consecutive chunks. It helps preserve context across chunk boundaries.

**Q4. What is the difference between Document Loader and Text Splitter?**

Document Loader reads and extracts the content. Text Splitter divides the extracted content into smaller chunks.

**Q5. Can we use YouTube videos as a data source in RAG?**

Yes. We can extract available YouTube transcripts and process them through the RAG ingestion pipeline.

**Q6. Does a Document Loader directly store documents in a Vector Database?**

No. It extracts the content and returns Document objects. The content is then split, converted into embeddings, and stored in a Vector Database.

**Q7. Why do we need metadata?**

Metadata helps identify the original source of a document or chunk, such as filename, page number, or video URL.

---

## 10. Key Takeaways

Remember this sequence:

```text
Document Loader
       |
       v
Text Splitter
       |
       v
Embedding Model
       |
       v
Vector Database
```

- Document Loader = Reads data.
- Text Splitter = Divides data into chunks.
- Embedding Model = Converts text into numerical vectors.
- Vector Database = Stores vectors and associated information.
- Retriever = Finds relevant chunks.
- LLM = Generates answers using retrieved context.

**Final Understanding:**

RAG allows us to connect external knowledge sources such as PDFs, websites, databases, and YouTube transcripts to an LLM without having to retrain the LLM on that information.

---

## 11. Hands-on Practice

Try these exercises to strengthen your understanding:

1. Extract text from a PDF using PyPDFLoader.
2. Extract text from multiple files using DirectoryLoader.
3. Split PDF content using RecursiveCharacterTextSplitter.
4. Extract an English transcript from a YouTube tutorial.
5. Split the YouTube transcript into chunks.
6. Generate embeddings using HuggingFaceEmbeddings.
7. Store the embeddings in FAISS.
8. Ask questions and retrieve relevant chunks from FAISS.

**Suggested mini-project:** Build a YouTube Tutorial Q&A Chatbot using LangChain, FAISS, and an LLM.

