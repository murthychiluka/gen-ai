# Generative AI (GenAI) – Complete Learning Guide

## 1. What is Generative AI?

Generative AI (GenAI) is a branch of Artificial Intelligence that can generate new content based on the information it has learned during training.

It can generate:

- Text
- Images
- Audio
- Videos
- Computer code
- Synthetic data

For example, when you ask ChatGPT:

"What is Amazon EKS?"

It generates a response based on patterns and knowledge learned during model training.

Other examples:

- ChatGPT – Text generation.
- Google Gemini – Text, image and multimodal capabilities.
- GitHub Copilot – Code generation.
- DALL-E – Image generation.
- AI video-generation applications – Video generation.

---

## 2. AI vs Machine Learning vs Deep Learning vs Generative AI

These concepts are related, but they are not the same.

```text
             ARTIFICIAL INTELLIGENCE
                       |
                       |
              MACHINE LEARNING
                       |
                       |
                DEEP LEARNING
                       |
                       |
              GENERATIVE AI
```

### Artificial Intelligence (AI)

AI is a broader field of computer science focused on building systems that perform tasks requiring human-like intelligence.

Example:

- Chatbots.
- Recommendation systems.
- Autonomous vehicles.

### Machine Learning (ML)

ML is a subset of AI where machines learn patterns from data instead of being explicitly programmed for every decision.

Example:

- Fraud detection.
- Email spam classification.
- Stock price prediction.

### Deep Learning (DL)

Deep Learning is a subset of ML that uses multi-layered artificial neural networks to learn complex patterns.

Example:

- Image recognition.
- Speech recognition.
- Natural language processing.

### Generative AI (GenAI)

GenAI uses models trained on large datasets to generate new content.

Example:

- Generating Python code.
- Creating images.
- Summarizing documents.
- Generating human-like responses.

### Comparison

| Technology | Main purpose | Example |
| --- | --- | --- |
| AI | Simulate intelligent behaviour | Virtual assistant |
| ML | Learn patterns from data | Fraud detection |
| DL | Learn complex patterns using neural networks | Image recognition |
| GenAI | Generate new content | ChatGPT |

**Important:** Generative AI is not limited to deep learning-based text generation. It includes several model architectures and modalities, including transformers and diffusion models.

---

## 3. What is an LLM?

LLM stands for Large Language Model.

An LLM is an AI model trained on large amounts of text data to understand and generate human-like language.

Examples:

- GPT models from OpenAI.
- Gemini from Google.
- Claude from Anthropic.
- Llama from Meta.
- Mistral models.

### How does an LLM work?

Consider the prompt:

```text
Explain Kubernetes in simple terms.
```

The LLM:

1. Receives the input.
2. Converts text into tokens.
3. Processes the tokens using its neural network.
4. Predicts the next token based on context.
5. Repeats the process to generate the response.

Example:

```text
Input:
What is Kubernetes?

             |
             v

       LLM Processing

             |
             v

Generated Response:

Kubernetes is a container orchestration
platform used to manage containerized
applications.
```

**Important:** LLMs generate responses by predicting tokens. They do not necessarily retrieve verified facts from a database every time they answer.

---

## 4. What is a Foundation Model?

A Foundation Model is a large model trained on broad datasets that can be adapted to perform different downstream tasks.

Examples:

- Text generation.
- Summarization.
- Translation.
- Question answering.
- Code generation.

An LLM is one type of foundation model.

Foundation models can also handle images, audio, video and other data types.

---

## 5. Types of LLM Models

### 5.1 Open-weight Models

These models make their trained weights available for download or use under their respective licences.

Examples:

- Llama.
- Mistral.
- Qwen.

Advantages:

- Can be deployed in your own infrastructure, subject to hardware and licence requirements.
- More control over model deployment.
- Can be customized or fine-tuned where supported.
- Useful for private or specialized applications.

### 5.2 Closed-weight Models

These models do not publicly provide their trained model weights.

Users generally access them through APIs or provider-managed applications.

Examples:

- OpenAI GPT models.
- Google Gemini models.
- Anthropic Claude models.

Advantages:

- Provider-managed infrastructure.
- No need to manage model-serving infrastructure.
- Easier API-based integration.
- Provider handles model updates and serving.

### Comparison

| Open-weight | Closed-weight |
| --- | --- |
| Weights available under applicable licence | Weights not publicly available |
| Can support self-hosting | Generally accessed through provider services |
| More deployment control | Less infrastructure management |
| Requires hosting resources if self-hosted | Provider manages model infrastructure |

**Note:** Open-weight does not automatically mean open-source. Check the licence and usage restrictions.

---

# PART 2: How LLMs Process Information

## 6. What are Tokens?

Tokens are the basic units of text processed by an LLM.

A token can represent:

- A complete word.
- Part of a word.
- A punctuation mark.
- A space or other text element.

Example:

```text
Input:
Generative AI is interesting.
```

Possible token representation:

```text
Generative | AI | is | interesting | .
```

Actual tokenization depends on the model's tokenizer.

### Why are tokens important?

Tokens are important because:

1. LLMs process input as tokens.
2. API usage and pricing often depend on token counts.
3. Context windows have token limits.
4. Output generation is limited by token settings.

### Input tokens vs Output tokens

| Input tokens | Output tokens |
| --- | --- |
| Information sent to the LLM | Information generated by the LLM |
| Includes instructions and prompts | Includes generated response |
| Also includes supplied context | Depends on generated response length |

---

## 7. What is a Context Window?

The context window represents the amount of information a model can process in a request or conversation.

It generally includes:

- System/developer instructions.
- User prompts.
- Conversation history.
- Retrieved documents.
- Other model inputs.
- Generated output, subject to model-specific limits.

Example:

```text
        SYSTEM INSTRUCTIONS
                +
          USER PROMPT
                +
       CONVERSATION HISTORY
                +
         RAG DOCUMENTS
                |
                v
               LLM
                |
                v
          GENERATED OUTPUT
```

### Why is the context window important?

Suppose a model supports a context window of 100,000 tokens.

If your application sends more information than the supported context limit, you need to reduce, summarize or otherwise manage the context.

**Remember:** Context window is measured in tokens, not simply the number of words or characters.

---

## 8. Temperature

Temperature controls the randomness or variability of generated responses.

Think of temperature as a creativity control.

### Low temperature

- More predictable responses.
- Less variation.
- Useful for factual or structured tasks.

Example:

```python
temperature = 0.1
```

### High temperature

- More varied responses.
- More creative output.
- Useful for brainstorming and creative writing.

Example:

```python
temperature = 0.9
```

The supported range depends on the model and API.

---

## 9. Top-K and Top-P

These parameters control how the model selects the next token.

### Top-K

Top-K restricts the next-token selection to the K most probable candidates.

Example:

Suppose the model predicts these possible next words:

| Word | Probability |
| --- | ---: |
| Cloud | 40% |
| Server | 30% |
| Network | 20% |
| Database | 7% |
| Other | 3% |

If Top-K = 3, the model considers only the three highest-probability candidates.

### Top-P

Top-P uses cumulative probability to select a group of candidate tokens.

Example:

Suppose Top-P = 0.9.

The model considers candidates until their cumulative probability reaches approximately 90%.

### Difference

| Top-K | Top-P |
| --- | --- |
| Selects a fixed number of candidates | Selects candidates based on cumulative probability |
| Example: K = 5 | Example: P = 0.9 |
| Fixed candidate count | Variable candidate count |

**Note:** Not every model/API supports both parameters. Avoid assuming that their values can always be combined.

---

## 10. What is an Embedding?

An embedding is a numerical representation of data, such as text, that captures useful semantic information.

In simple terms, embeddings convert text into numerical vectors so that computers can compare the meaning of different pieces of text.

Example:

```text
Sentence 1:
I want to learn Kubernetes.

Sentence 2:
I want to understand container orchestration.

Sentence 3:
I like cooking food.
```

An embedding model converts each sentence into a vector.

```text
Sentence 1 -> [0.12, 0.45, 0.78, ...]
Sentence 2 -> [0.15, 0.43, 0.81, ...]
Sentence 3 -> [0.89, 0.22, 0.11, ...]
```

The first two sentences may have higher semantic similarity because their meanings are related.

### Why are embeddings used?

- Semantic search.
- RAG applications.
- Document retrieval.
- Recommendation systems.
- Similarity matching.

### Popular embedding models

- OpenAI embedding models.
- Google embedding models.
- Sentence Transformers.
- BGE embedding models.

---

# PART 3: Transformer Architecture

## 11. What is a Transformer?

A Transformer is a neural network architecture introduced in the research paper:

**Attention Is All You Need (2017).**

Transformers are widely used in modern LLMs.

The architecture uses attention mechanisms to understand relationships between tokens in a sequence.

### Why were Transformers important?

Earlier sequence-processing approaches such as RNNs and LSTMs processed information sequentially.

Transformers introduced mechanisms that allow relationships between different tokens to be processed more efficiently, including through parallel computation during training.

### Basic Transformer architecture

```text
          INPUT TEXT
               |
               v
           TOKENIZER
               |
               v
         TOKEN EMBEDDINGS
               |
               v
       POSITIONAL INFORMATION
               |
               v
       TRANSFORMER LAYERS
               |
       -------------------
       |                 |
       v                 v
   ATTENTION        FEED FORWARD
       |                 |
       -------------------
               |
               v
        OUTPUT LAYER
               |
               v
        NEXT TOKEN
               |
               v
       GENERATED TEXT
```

---

## 12. What is Attention?

Attention allows a model to determine which parts of the input are important when processing a particular token.

Example:

```text
The dog chased the ball because it was excited.
```

The model needs to understand what "it" refers to based on the surrounding context.

Attention mechanisms help the model learn relationships between words and tokens.

### Self-Attention

Self-attention allows each token to consider information from other tokens in the same input sequence.

### Query, Key and Value (Q, K, V)

These are three important components of the attention mechanism.

- Query (Q): What information am I looking for?
- Key (K): What information does each token represent for matching?
- Value (V): What information should be passed forward?

The model calculates attention scores using queries and keys, then uses those scores to combine values.

### Multi-Head Attention

Instead of learning only one attention relationship, multiple attention heads learn different relationships in parallel.

For example:

- One head may focus on grammatical relationships.
- Another may focus on semantic relationships.
- Another may focus on long-distance dependencies.

These are illustrative examples, not fixed roles assigned to individual heads.

---

## 13. Encoder vs Decoder

Transformers can be designed using encoder, decoder or encoder-decoder architectures.

### Encoder-only models

Primarily designed to understand and represent input.

Example:

- BERT.

Common use cases:

- Classification.
- Semantic similarity.
- Information extraction.

### Decoder-only models

Primarily designed to generate tokens sequentially.

Examples:

- GPT-style models.
- Llama-style models.

Common use cases:

- Text generation.
- Code generation.
- Conversational AI.

### Encoder-decoder models

Use an encoder to process input and a decoder to generate output.

Example:

- T5.

Common use cases:

- Translation.
- Summarization.
- Text-to-text tasks.

---

# PART 4: Prompt Engineering

## 14. What is Prompt Engineering?

Prompt engineering is the process of designing effective instructions or prompts to obtain useful responses from an LLM.

A good prompt should clearly explain:

- What the model needs to do.
- The context.
- Expected output.
- Any restrictions.

### Poor prompt

```text
Explain AWS.
```

### Better prompt

```text
You are an experienced AWS architect.

Explain Amazon EKS in simple terms.

Include:
1. What EKS is.
2. Why it is used.
3. Its major components.
4. A practical DevOps example.

Use simple language.
```

The second prompt provides more context and clearer expectations.

---

## 15. Types of Prompting Techniques

### 15.1 Zero-Shot Prompting

Provide instructions without giving examples.

Example:

```text
Classify this email as spam or not spam.
```

### 15.2 One-Shot Prompting

Provide one example to guide the model.

Example:

```text
Example:

Input: The server is unavailable.
Output: Incident

Now classify:

Input: The application is running normally.
```

### 15.3 Few-Shot Prompting

Provide multiple examples before asking the model to perform a task.

Useful when a specific response format or classification pattern is required.

### 15.4 Chain-of-Thought Prompting

A prompting approach intended to encourage multi-step reasoning.

Example:

```text
Analyse the problem carefully and provide
a structured explanation of your conclusion.
```

### 15.5 Role-Based Prompting

Assign a role to the LLM.

Example:

```text
You are an experienced DevOps engineer.
Explain Kubernetes troubleshooting.
```

### 15.6 Structured Output Prompting

Ask the LLM to return data in a specific format.

Example:

```text
Return the result in JSON format:

{
  "issue": "",
  "root_cause": "",
  "solution": ""
}
```

---

# PART 5: Retrieval-Augmented Generation (RAG)

## 16. What is RAG?

RAG stands for Retrieval-Augmented Generation.

RAG is an approach that combines information retrieval with LLM generation.

Instead of depending only on information learned during model training, the application retrieves relevant information from external data sources and provides it to the LLM as context.

### Why do we need RAG?

Consider an organization that has internal documentation:

- Company policies.
- Technical documents.
- Infrastructure architecture.
- Deployment procedures.
- Troubleshooting guides.

A general LLM may not know these private documents.

RAG allows an application to retrieve relevant information from those documents before generating an answer.

### Basic RAG architecture

```text
          USER QUESTION
                |
                v
          EMBEDDING MODEL
                |
                v
         VECTOR DATABASE
                |
                v
       RETRIEVE RELEVANT DATA
                |
                v
       CONTEXT + USER QUESTION
                |
                v
               LLM
                |
                v
         GENERATED ANSWER
```

---

## 17. RAG Ingestion Pipeline

Before retrieving information, documents need to be processed and stored.

### Step 1: Data Ingestion

Collect information from:

- PDF files.
- Word documents.
- Websites.
- Databases.
- Text files.
- Internal documentation.

### Step 2: Document Loading

Read the documents using appropriate document loaders.

### Step 3: Chunking

Split large documents into smaller sections called chunks.

Why?

Because processing an entire large document may be inefficient or exceed the available context window.

Example:

```text
Original Document
       |
       v
----------------------
|                    |
|   Large Document   |
|                    |
----------------------
       |
       v
    Chunking
       |
       v
  ---------------
  | Chunk 1     |
  | Chunk 2     |
  | Chunk 3     |
  | Chunk 4     |
  ---------------
```

### Step 4: Embedding Generation

Convert each chunk into a numerical vector using an embedding model.

### Step 5: Store in Vector Database

Store embeddings along with their associated text and metadata.

Examples:

- Pinecone.
- Chroma.
- FAISS.
- Weaviate.
- Milvus.
- Qdrant.

---

## 18. Chunk Size and Chunk Overlap

### Chunk Size

Chunk size determines how much text is included in each chunk.

If you increase chunk size:

- More text fits into a single chunk.
- Fewer chunks are created.
- Each chunk contains more information.

If you decrease chunk size:

- Less text fits into each chunk.
- More chunks are created.
- Each chunk contains less information.

### Chunk Overlap

Chunk overlap means repeating some text from the previous chunk in the next chunk.

Why is overlap useful?

It helps preserve context when important information spans across chunk boundaries.

Example:

```text
Document:

A B C D E F G H I J

Chunk Size = 5
Overlap = 2

Chunk 1:
A B C D E

Chunk 2:
D E F G H

Chunk 3:
G H I J
```

### Important considerations

| Chunk size | Potential impact |
| --- | --- |
| Too small | Context may be fragmented |
| Too large | Retrieval may include irrelevant information |
| Appropriate | Better balance between context and retrieval precision |

The ideal chunk size depends on document structure, embedding model, retrieval strategy and the application.

---

## 19. Similarity Search

After generating embeddings, the system needs to find documents that are semantically similar to the user's question.

Common similarity methods:

- Cosine similarity.
- Dot product.
- Euclidean distance.

Example:

User question:

```text
How do I restart a Kubernetes pod?
```

The vector database searches for relevant document chunks related to Kubernetes pod restarts.

It retrieves the most relevant chunks based on the selected search strategy.

---

## 20. Approximate Nearest Neighbour (ANN)

ANN stands for Approximate Nearest Neighbour.

It is a technique used to find vectors that are close to a query vector without necessarily checking every stored vector.

Why is ANN useful?

Imagine a vector database containing 10 million document embeddings.

Searching every vector individually can be expensive.

ANN algorithms use indexing techniques to speed up similarity search, trading some search accuracy for performance.

Examples:

- HNSW.
- IVF.
- Product Quantization.

### ANN vs Exact Nearest Neighbour

| Exact search | ANN |
| --- | --- |
| Searches for exact nearest neighbours | Searches for approximate nearest neighbours |
| Can be computationally expensive at scale | Usually faster at scale |
| Exact results according to the chosen distance metric | May miss some true nearest neighbours |

---

## 21. Reranking

Reranking is an additional retrieval stage that reorders retrieved documents based on their relevance to the user's query.

Example:

```text
User Question
      |
      v
Vector Search
      |
      v
Top 10 Documents
      |
      v
Reranking Model
      |
      v
Best 3 Documents
      |
      v
LLM
      |
      v
Final Answer
```

Why use reranking?

Initial vector retrieval may return documents that are semantically similar but not necessarily the most relevant.

Reranking helps select better candidates.

### Retrieval vs Reranking

| Retrieval | Reranking |
| --- | --- |
| Finds candidate documents | Reorders candidate documents |
| Usually optimized for speed | Usually performs more detailed relevance scoring |
| Can return many candidates | Can select a smaller, better-ranked set |

---

## 22. RAG Evaluation

A RAG application should be evaluated to ensure that retrieved information and generated responses are reliable.

Important evaluation metrics:

### Faithfulness

Does the generated response stay consistent with the retrieved context?

### Groundedness

Is the answer supported by the supplied source information?

### Answer Relevance

Does the answer actually address the user's question?

### Context Relevance

Are the retrieved documents relevant to the question?

### Retrieval Precision

How many of the retrieved documents are actually relevant?

### Retrieval Recall

How much of the relevant information was successfully retrieved?

### Example

Suppose the user asks:

"What is the default port of HTTP?"

Retrieved document says:

"HTTP normally uses port 80."

If the LLM responds:

"HTTP uses port 443."

The answer is incorrect and not grounded in the retrieved context.

---

# PART 6: Fine-Tuning and Model Customization

## 23. What is Fine-Tuning?

Fine-tuning means taking a pretrained model and training it further using a specific dataset to improve its performance on particular tasks.

Example:

You have a general-purpose LLM.

You want to adapt it to understand your company's technical support terminology and answer in a particular format.

You can consider fine-tuning with a carefully prepared dataset.

### Basic process

```text
      PRETRAINED MODEL
              |
              v
       TRAINING DATASET
              |
              v
         FINE-TUNING
              |
              v
       CUSTOMIZED MODEL
              |
              v
      SPECIFIC TASKS
```

### Fine-Tuning vs RAG

| Fine-Tuning | RAG |
| --- | --- |
| Changes model parameters | Supplies external context |
| Uses training datasets | Uses retrieved documents |
| Useful for behaviour and task adaptation | Useful for external and frequently changing knowledge |
| Training process required | Retrieval pipeline required |

**Important:** Fine-tuning is not automatically the best solution for adding new factual knowledge. RAG is often more suitable when information changes frequently.

---

## 24. What is LoRA?

LoRA stands for Low-Rank Adaptation.

It is a parameter-efficient fine-tuning technique that allows a model to be adapted by training a smaller set of additional parameters rather than updating all model weights.

Advantages:

- Reduced trainable parameters.
- Lower memory requirements compared with full fine-tuning.
- More efficient customization.

### What is QLoRA?

QLoRA combines quantization with LoRA.

It allows fine-tuning a quantized base model while training LoRA adapters, reducing memory requirements.

### Comparison

| Full Fine-Tuning | LoRA | QLoRA |
| --- | --- | --- |
| Updates many or all model parameters | Trains adapter parameters | Trains adapter parameters on a quantized base model |
| Higher resource requirements | More resource-efficient | Further reduces base-model memory requirements |
| Full model adaptation | Parameter-efficient adaptation | Quantized parameter-efficient adaptation |

---

## 25. What is Quantization?

Quantization reduces the numerical precision used to represent model weights.

For example:

```text
FP32 -> 32-bit floating point
FP16 -> 16-bit floating point
INT8 -> 8-bit integer
INT4 -> 4-bit integer
```

Benefits:

- Reduced memory consumption.
- Potentially faster inference.
- Easier deployment on resource-constrained hardware.

Trade-off:

Lower precision can affect model quality, depending on the model and quantization method.

---

# PART 7: AI Agents and Agentic AI

## 26. What is an AI Agent?

An AI Agent is an AI-powered system that can use a model, tools and context to perform tasks toward a specified goal.

Unlike a simple LLM application, an agent can decide when additional information or tool execution is required.

Example:

User asks:

"Check why my EKS application is unavailable."

The agent may:

1. Check Kubernetes deployment status.
2. Retrieve pod information.
3. Read application logs.
4. Inspect service configuration.
5. Analyse the findings.
6. Recommend corrective actions.

### Basic architecture

```text
           USER
             |
             v
          AI AGENT
             |
             v
            LLM
             |
       -------------
       |           |
       v           v
    TOOL 1       TOOL 2
       |           |
       v           v
    AWS API    Kubernetes API
       |           |
       -------------
             |
             v
        TOOL RESULTS
             |
             v
            LLM
             |
             v
       FINAL RESPONSE
```

---

## 27. LLM vs AI Agent

| LLM | AI Agent |
| --- | --- |
| Generates responses | Works towards a goal |
| Usually responds to prompts | Can decide to use tools |
| Does not inherently perform external actions | Can perform external actions through integrations |
| Can be stateless between requests | Can maintain state through application infrastructure |

An AI agent uses an LLM as its reasoning or decision-making component, but an LLM alone is not necessarily an agent.

---

## 28. What is Agentic AI?

Agentic AI refers to AI systems designed to perform tasks with varying degrees of autonomy.

These systems can:

- Understand goals.
- Plan tasks.
- Use tools.
- Evaluate results.
- Adjust their approach.
- Complete multi-step workflows.

Example:

An AI DevOps agent receives:

"Investigate the production deployment failure."

It can gather information from monitoring, Kubernetes and deployment systems, then summarize the findings.

Destructive operations should require suitable authorization and approval.

---

## 29. What is ReAct?

ReAct stands for Reasoning and Acting.

It is an approach in which an LLM alternates between reasoning about a task and taking actions using tools.

Basic workflow:

```text
       USER QUESTION
             |
             v
          REASON
             |
             v
           ACT
             |
             v
        OBSERVATION
             |
             v
          REASON
             |
             v
       FINAL ANSWER
```

Example:

User asks:

"What is the status of my EC2 instance?"

The agent:

1. Determines that AWS information is required.
2. Calls an EC2 status tool.
3. Observes the result.
4. Provides the answer.

---

## 30. Single-Agent vs Multi-Agent Systems

### Single-Agent System

One agent handles the complete task.

Example:

An AI assistant that analyses application logs.

### Multi-Agent System

Multiple specialized agents collaborate to complete a task.

Example:

An AI stock analysis application.

```text
              USER
                |
                v
         ORCHESTRATOR
                |
       -------------------
       |        |        |
       v        v        v
    RESEARCH  ANALYSIS  SENTIMENT
     AGENT     AGENT     AGENT
       |        |        |
       -------------------
                |
                v
        RECOMMENDATION
             AGENT
                |
                v
          FINAL OUTPUT
```

Each agent performs a specialized responsibility.

---

## 31. What is LangGraph?

LangGraph is a framework for building stateful and multi-step agentic workflows.

Important concepts:

### State

Stores information shared between workflow nodes.

### Nodes

Functions or agents that perform individual tasks.

### Edges

Define the execution flow between nodes.

### Conditional Edges

Determine which node should execute next based on a condition.

### Checkpointing

Saves workflow state at defined points so that execution can resume or be inspected.

### Reducers

Define how updates to state fields are combined.

### Subgraphs

Allow smaller workflows to be embedded within larger workflows.

### Interrupts

Pause workflow execution to support human-in-the-loop interactions.

### Time Travel

Allows developers to inspect previous workflow states and replay or branch execution from earlier checkpoints.

---

# PART 8: MCP – Model Context Protocol

## 32. What is MCP?

MCP stands for Model Context Protocol.

It is an open standard that enables AI applications to communicate with external tools, data sources and services through a standardized protocol.

Think of MCP as a USB connector for AI applications.

It provides a common way for AI applications to connect with different external systems.

### MCP Architecture

```text
             USER
               |
               v
           MCP HOST
          AI APP / IDE
               |
               v
           MCP CLIENT
               |
               v
           MCP SERVER
               |
       -------------------
       |        |        |
       v        v        v
     TOOLS   RESOURCES  PROMPTS
       |        |        |
       v        v        v
      AWS    Database  Templates
```

### Three important MCP capabilities

| Capability | Purpose |
| --- | --- |
| Tools | Perform actions |
| Resources | Provide information |
| Prompts | Reusable prompt templates |

### Example

An AI DevOps assistant can use:

- AWS MCP Server.
- Kubernetes MCP Server.
- GitHub MCP Server.
- Database MCP Server.

This allows the assistant to retrieve operational information and request approved actions through standardized integrations.

---

# PART 9: Multimodal AI

## 33. What is Multimodal AI?

Multimodal AI refers to AI models that can process or generate more than one type of data.

Examples:

- Text.
- Images.
- Audio.
- Video.

### Example

User uploads an image of a Kubernetes error message and asks:

"Explain this error and suggest a fix."

A multimodal model can analyse the image and generate a textual explanation.

### Types

| Type | Example |
| --- | --- |
| Text-to-Text | Question answering |
| Text-to-Image | Image generation |
| Image-to-Text | Image description |
| Speech-to-Text | Audio transcription |
| Text-to-Speech | Voice generation |
| Video-to-Text | Video summarization |

---

# PART 10: Vector Databases and Graph Databases

## 34. What is a Vector Database?

A vector database stores and searches numerical vector representations called embeddings.

It is commonly used in:

- Semantic search.
- RAG applications.
- Recommendation systems.
- Similarity matching.

Examples:

- Pinecone.
- Chroma.
- Qdrant.
- Weaviate.
- Milvus.

### Vector database workflow

```text
        DOCUMENTS
            |
            v
      EMBEDDING MODEL
            |
            v
       VECTOR DATA
            |
            v
      VECTOR DATABASE
            |
            v
      SIMILARITY SEARCH
```

---

## 35. What is a Graph Database?

A graph database stores information as:

- Nodes.
- Relationships.
- Properties.

Example:

```text
       EMPLOYEE
           |
           | WORKS_FOR
           |
           v
        COMPANY
           |
           | USES
           |
           v
        KUBERNETES
```

Examples:

- Neo4j.
- Amazon Neptune.

### Vector Database vs Graph Database

| Vector Database | Graph Database |
| --- | --- |
| Stores embeddings | Stores nodes and relationships |
| Semantic similarity search | Relationship-based queries |
| Useful for RAG retrieval | Useful for connected knowledge |
| Similarity-based retrieval | Graph traversal |

### GraphRAG

GraphRAG combines graph-based information retrieval with LLM generation.

It can help applications understand relationships between entities and provide context that might be difficult to retrieve using vector similarity alone.

---

# PART 11: GenAI Application Architecture

## 36. Typical GenAI Application Architecture

A production GenAI application may contain the following components:

```text
                 USER
                   |
                   v
              FRONTEND
                   |
                   v
              BACKEND API
                   |
                   v
           APPLICATION LOGIC
                   |
          -------------------
          |                 |
          v                 v
       RAG PIPELINE       LLM API
          |                 |
          v                 |
     VECTOR DATABASE       |
          |                 |
          v                 |
     RETRIEVED CONTEXT      |
          |                 |
          --------+---------
                  |
                  v
                 LLM
                  |
                  v
             FINAL RESPONSE
                  |
                  v
               FRONTEND
```

### Typical technology stack

| Layer | Example technologies |
| --- | --- |
| Frontend | Streamlit, React |
| Backend | FastAPI, Flask |
| Programming | Python |
| LLM | OpenAI, Gemini, Claude |
| Framework | LangChain, LangGraph |
| Embeddings | OpenAI, BGE, Sentence Transformers |
| Vector DB | Chroma, Pinecone, Qdrant |
| Graph DB | Neo4j |
| Monitoring | LangSmith, OpenTelemetry |
| Deployment | Docker, Kubernetes |
| CI/CD | GitHub Actions, Jenkins |
| Cloud | AWS, Azure, GCP |

---

# PART 12: GenAI Evaluation and Security

## 37. What is Hallucination?

Hallucination occurs when an LLM generates information that sounds convincing but is incorrect, unsupported or fabricated.

Example:

User asks:

"What is the default port of HTTPS?"

Incorrect response:

"HTTPS uses port 8080."

Correct response:

"HTTPS normally uses port 443."

### How can we reduce hallucinations?

- Use RAG.
- Provide relevant context.
- Improve prompt instructions.
- Validate outputs.
- Use trusted sources.
- Implement evaluation pipelines.
-
