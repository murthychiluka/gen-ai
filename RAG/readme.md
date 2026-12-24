# RAG Pipelines vs LLM Pipelines – Understanding the Difference

## 1. Introduction

In Retrieval-Augmented Generation (RAG), we build two important pipelines:

1. **Ingestion Pipeline**
2. **Retrieval Pipeline**

A common question is:

**Does the same process happen inside an LLM under the hood?**

The answer is: Yes, an LLM also has processes to prepare information and use it during inference, but they are fundamentally different from RAG ingestion and retrieval pipelines.

To understand this, let's compare both architectures.

---

## 2. RAG Architecture

In RAG, we explicitly develop two pipelines.

### A. Ingestion Pipeline

The ingestion pipeline prepares external documents and stores them in a vector database before users ask questions.

**Workflow:**

```text
Documents (PDF, DOCX, TXT)
          |
          v
   Document Loading
          |
          v
       Chunking
          |
          v
   Embedding Model
          |
          v
    Vector Database
          |
          v
  Stored and Ready for Retrieval
```

**Explanation:**

1. **Document Loading:** Load documents from different sources such as PDF, DOCX, TXT, websites, etc.
2. **Chunking:** Split large documents into smaller chunks.
3. **Embedding:** Convert text chunks into numerical vectors using an embedding model.
4. **Vector Database:** Store embeddings along with their associated text chunks and metadata.

Examples of vector databases:

- ChromaDB
- FAISS
- Pinecone
- Weaviate
- Qdrant

### B. Retrieval Pipeline

The retrieval pipeline runs when a user asks a question.

**Workflow:**

```text
       User Query
           |
           v
    Query Embedding
           |
           v
    Similarity Search
           |
           v
  Relevant Chunks Retrieved
           |
           v
  LLM + Context + User Query
           |
           v
      Final Answer
```

**Explanation:**

1. **User Query:** The user asks a question.
2. **Query Embedding:** Convert the question into a numerical vector.
3. **Similarity Search:** Search the vector database for relevant chunks.
4. **Context Retrieval:** Retrieve the most relevant document chunks.
5. **LLM Processing:** Pass the retrieved context and original question to the LLM.
6. **Response Generation:** The LLM generates an answer using the supplied context and its learned knowledge.

---

## 3. What Happens Inside an LLM?

An LLM also has two major phases:

1. Training Phase
2. Inference Phase

However, these are not the same as RAG ingestion and retrieval.

### A. Training Phase

The training phase happens before users interact with the model.

**Workflow:**

```text
     Large Training Datasets
               |
               v
  Data Cleaning and Preprocessing
               |
               v
          Tokenization
               |
               v
      Neural Network Training
               |
               v
       Learned Model Weights
```

**Explanation:**

1. **Training Data:** The model receives large amounts of text and potentially other types of data.
2. **Data Preprocessing:** Data is cleaned and prepared for training.
3. **Tokenization:** Text is converted into smaller units called tokens.
4. **Model Training:** The neural network learns patterns, relationships, grammar, and other representations.
5. **Model Weights:** The learned information is represented in the model's parameters (weights).

**Important:**

Unlike RAG, an LLM does not normally store every training document as retrievable chunks in a vector database.

Instead, it learns statistical patterns and representations through its model weights.

### B. Inference Phase

Inference happens when a user sends a prompt to an already trained LLM.

Example:

```python
question = "What is Kubernetes?"
```

**Workflow:**

```text
        User Prompt
             |
             v
         Tokenization
             |
             v
 Token Embeddings + Positional Information
             |
             v
      Transformer Layers
    (Attention + Neural Network)
             |
             v
 Next Token Probability Calculation
             |
             v
       Token Generation
             |
             v
        Final Response
```

**Explanation:**

1. **User Prompt:** The user enters a question.
2. **Tokenization:** The prompt is converted into tokens.
3. **Token Embeddings:** Tokens are converted into numerical representations.
4. **Transformer Layers:** The model processes the representations using attention and neural network computations.
5. **Next Token Prediction:** The model calculates probabilities for possible next tokens.
6. **Token Generation:** The model generates tokens one by one until the response is complete.

The LLM does not normally perform a RAG-style vector database search during ordinary inference.

---

## 4. RAG vs LLM: Direct Comparison

| RAG | LLM |
|---|---|
| Ingestion Pipeline | Training Pipeline |
| Document Loading | Training Data Preparation |
| Chunking | Tokenization |
| Embedding Generation | Token Embeddings |
| Vector Database | Learned Model Weights |
| Retrieval Pipeline | Inference Pipeline |
| Similarity Search | Attention Computations |
| Retrieved Context | Context Window |
| Generated Answer | Generated Answer |

**Important clarification:**

This comparison shows conceptual similarities, not identical operations.

For example:

- RAG embeddings are often generated by a separate embedding model.
- Token embeddings are part of the LLM architecture.
- A vector database stores retrievable document representations.
- LLM weights store learned parameters, not a searchable copy of all training documents.

---

## 5. How RAG and LLM Work Together

This is where things become interesting!

RAG and LLM are complementary technologies.

When building a RAG application, we combine both systems.

**Architecture:**

```text
       External Documents
               |
               v
       RAG Ingestion Pipeline
               |
               v
        Vector Database
               |
               |
         User Question
               |
               v
       RAG Retrieval Pipeline
               |
               v
       Relevant Document Chunks
               |
               v
      LLM + Retrieved Context
               |
               v
        LLM Inference
               |
               v
          Final Answer
```

### Step-by-step explanation

1. RAG ingestion prepares external knowledge.
2. RAG retrieval finds relevant information based on the user's question.
3. The retrieved information is passed to the LLM as context.
4. The LLM uses its learned parameters and supplied context to generate a response.

### Remember:

- **RAG:** Provides access to external knowledge.
- **LLM:** Uses learned parameters and supplied context to generate responses.

---

## 6. Pretraining vs Fine-Tuning vs RAG

These are three different concepts.

| Concept | Description |
|---|---|
| Pretraining | The model learns general patterns from large datasets. |
| Fine-Tuning | An already trained model is further trained on a specialized dataset to adjust its behavior. |
| RAG | Provides external information at inference time without requiring model weights to be retrained. |

### Example

Suppose we have a Kubernetes LLM application.

**Pretraining:**
The model learns general programming, language, and technical knowledge.

**Fine-Tuning:**
We further train the model on specialized Kubernetes-related examples to improve its behavior on specific tasks.

**RAG:**
We provide the latest Kubernetes documentation through a vector database so that the model can answer questions using updated information.

---

## 7. Important Concepts to Remember

| Component | Purpose |
|---|---|
| LLM Training | Learns patterns from training data |
| LLM Weights | Store learned model parameters |
| Tokenizer | Converts text into tokens |
| Token Embeddings | Converts tokens into numerical representations |
| Transformer | Processes token representations |
| Attention | Helps the model relate information across tokens |
| Context Window | Holds the input and generated context available during inference |
| RAG Ingestion | Prepares external documents |
| RAG Retrieval | Finds relevant document chunks |
| Vector Database | Stores embeddings and associated document information |

---

## 8. Test Your Understanding

**Question:**

Suppose I upload a new PDF containing the latest Kubernetes documentation into my RAG application.

Where does this new information get stored?

A. Inside the LLM model weights.

B. Inside the vector database as embeddings and associated document chunks.

C. Inside the LLM tokenizer.

D. Inside the transformer attention layers.

**Correct Answer: B**

The new document is processed by the RAG ingestion pipeline. Its chunks are converted into embeddings and stored in the vector database, along with the associated text and metadata.

The LLM weights remain unchanged.

---

## 9. Final Takeaway

Think of the architecture this way:

**LLM:**

- Training → Learns knowledge and patterns.
- Inference → Uses learned parameters to generate responses.

**RAG:**

- Ingestion → Prepares external knowledge.
- Retrieval → Finds relevant information.

**RAG + LLM:**

- RAG retrieves relevant external information.
- LLM uses that information along with its learned knowledge to generate an answer.

**One-line summary:**

> RAG retrieves knowledge when needed, whereas an LLM generates responses using patterns learned during training and information available in its context window.

---

## 10. Further Learning

Recommended topics to explore:

1. Transformer Architecture
2. Tokenization and Token Embeddings
3. Self-Attention Mechanism
4. Context Window and KV Cache
5. Pretraining and Fine-Tuning
6. RAG Architecture and Advanced Retrieval
7. Semantic Search and Vector Databases
8. Agentic RAG

**My learning note:** Understanding the difference between model training, inference, and RAG pipelines is fundamental to becoming proficient in Generative AI and Agentic AI engineering.
