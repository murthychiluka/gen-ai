

# LangChain 

## 1. What is LangChain?

**LangChain is an open-source framework used to build applications powered by Large Language Models (LLMs).**

It provides reusable components to connect LLMs with:
- Prompts
- External data sources
- Documents
- Vector databases
- APIs and tools
- Memory mechanisms
- Agents

### Why do we need LangChain?

Imagine we want to build an AI chatbot that answers questions about our company's internal documents.

Without LangChain, we may need to write separate code to:
1. Connect to an LLM.
2. Create prompts.
3. Read documents.
4. Split documents into chunks.
5. Generate embeddings.
6. Store embeddings in a vector database.
7. Retrieve relevant information.
8. Send retrieved information to the LLM.
9. Process the response.

LangChain provides reusable components to simplify these tasks.

**Important:** LangChain is not an LLM. It is a framework that helps us build applications using LLMs.

---

## 2. LangChain Architecture

A simplified LangChain application looks like this:

```text
                 User Input
                     |
                     v
               Prompt Template
                     |
                     v
                    LLM
                     |
                     v
               Output Parser
                     |
                     v
                Final Output
```

For a RAG application:

```text
             Documents
                 |
                 v
           Document Loader
                 |
                 v
            Text Splitter
                 |
                 v
             Embeddings
                 |
                 v
           Vector Database
                 |
                 |
User Question   |
      |          |
      v          |
Query Embedding  |
      |          |
      v          |
  Retriever <----+
      |
      v
Relevant Documents
      |
      v
Prompt Template
      |
      v
      LLM
      |
      v
  Final Answer
```

---

## 3. Important LangChain Components

| Component | Purpose |
|---|---|
| Models | Connect to LLMs and embedding models |
| Prompts | Define instructions for the LLM |
| Messages | Represent system, user and assistant messages |
| Output Parsers | Convert LLM responses into required formats |
| Document Loaders | Load data from different sources |
| Text Splitters | Divide documents into smaller chunks |
| Embeddings | Convert text into numerical vectors |
| Vector Stores | Store and search vector representations |
| Retrievers | Retrieve relevant documents |
| Chains | Connect multiple processing steps |
| Tools | Allow models to interact with external functions |
| Agents | Decide which tools to use and when |
| Callbacks | Track execution, events and intermediate information |

---

## 4. Installing LangChain

We can use Python and `uv` for package management.

### Step 1: Create a project

```bash
mkdir langchain-learning
cd langchain-learning
```

### Step 2: Initialize the project

```bash
uv init
```

### Step 3: Create a virtual environment

```bash
uv venv
```

### Step 4: Install LangChain

```bash
uv add langchain langchain-core langchain-community
```

Install Groq integration:

```bash
uv add langchain-groq
```

Other integrations can be installed separately depending on the use case.

---

## 5. Connecting LangChain with an LLM

Let's connect LangChain with a Groq-hosted model.

### Step 1: Configure API Key

Set your API key as an environment variable.

Git Bash:

```bash
export GROQ_API_KEY="your_api_key"
```

For persistent Windows configuration, use environment variables in Windows Settings.

Never commit API keys to GitHub.

### Step 2: Create Python Code

File: `main.py`

```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

response = llm.invoke(
    "Explain LangChain in simple terms"
)

print(response.content)
```

Run:

```bash
uv run main.py
```

### Understanding the Code

- `ChatGroq`: Connects LangChain to a Groq chat model.
- `model`: Specifies the model to use.
- `temperature`: Controls response variation.
- `invoke()`: Sends the input to the model.
- `response.content`: Retrieves the generated text.

The model name and availability depend on the provider's current model catalogue.

---

## 6. Prompt Templates

Prompt templates help us create reusable prompts.

Instead of writing a new prompt every time, we define a template with placeholders.

### Example

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in simple terms."
)

formatted_prompt = prompt.invoke({
    "topic": "Kubernetes"
})

print(formatted_prompt)
```

Here, `{topic}` is a dynamic variable.

We can pass different topics without changing the template.

### ChatPromptTemplate with System and Human Messages

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an experienced DevOps engineer."),
    ("human", "Explain {topic} in simple terms.")
])

result = prompt.invoke({
    "topic": "Docker"
})

print(result)
```

- System message: Defines the assistant's behavior.
- Human message: Contains the actual user request.

---

## 7. Output Parsers

An LLM generally returns a text response.

Sometimes applications need structured output rather than plain text.

LangChain provides output parsers to help convert responses.

### Example: StrOutputParser

```python
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

parser = StrOutputParser()

chain = llm | parser

response = chain.invoke(
    "Explain what an API is"
)

print(response)
```

Here:

- LLM generates a response.
- `StrOutputParser` extracts the text.
- `|` connects components into a chain.

Other useful parsers include:
- `JsonOutputParser`
- `PydanticOutputParser`

For reliable structured data, use schema validation and model-supported structured output when available.

---

## 8. LangChain Expression Language (LCEL)

LCEL stands for **LangChain Expression Language**.

It allows us to combine components using the pipe operator (`|`).

### Example

```python
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in simple terms."
)

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

parser = StrOutputParser()

chain = prompt | llm | parser

response = chain.invoke({
    "topic": "Kubernetes Services"
})

print(response)
```

### Understanding the flow

```text
Input
  |
  v
Prompt Template
  |
  v
LLM
  |
  v
Output Parser
  |
  v
Final Text
```

The pipe operator connects the output of one component to the input of the next.

---

## 9. Document Loaders

Document loaders help us load data from different sources.

Examples:

- PDF files
- Text files
- CSV files
- Websites
- YouTube videos
- Word documents

### Example: Loading a Text File

```python
from langchain_community.document_loaders import TextLoader

loader = TextLoader("sample.txt")

documents = loader.load()

print(documents[0].page_content)
```

### Example: Loading a PDF

Install the PDF dependency:

```bash
uv add pypdf
```

Python code:

```python
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("sample.pdf")

documents = loader.load()

for doc in documents:
    print(doc.page_content)
```

A loader generally returns a list of `Document` objects.

Each document contains:

- `page_content`: Extracted text.
- `metadata`: Additional information such as source and page number.

---

## 10. Text Splitters

Large documents are usually divided into smaller chunks before embedding.

This process is called **chunking**.

Why do we need chunking?

- LLMs have context-window limits.
- Smaller chunks can improve retrieval precision.
- It becomes easier to retrieve relevant sections.
- Large documents become manageable.

### Example: RecursiveCharacterTextSplitter

Install:

```bash
uv add langchain-text-splitters
```

Python:

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Kubernetes is a container orchestration platform.

It manages containerized applications.

It provides scaling, deployment and self-healing.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

chunks = splitter.split_text(text)

for chunk in chunks:
    print(chunk)
    print("----------------")
```

### Important Parameters

| Parameter | Meaning |
|---|---|
| chunk_size | Maximum target chunk size |
| chunk_overlap | Shared content between consecutive chunks |
| separators | Preferred splitting boundaries |

Note: `RecursiveCharacterTextSplitter` measures chunk size in characters by default, unless configured with a different length function.

---

## 11. Embeddings

Embeddings convert text into numerical vectors.

For example:

```text
"Kubernetes manages containers"
              |
              v
       Embedding Model
              |
              v
 [0.21, 0.45, 0.12, 0.89, ...]
```

Why do we need embeddings?

They help computers compare the semantic meaning of text.

For example:

- "What is Kubernetes?"
- "Explain Kubernetes."

Although the sentences are different, their meanings are similar.

Embedding models can represent these sentences as vectors that may be close in vector space.

### Example Using Hugging Face Embeddings

Install:

```bash
uv add sentence-transformers langchain-huggingface
```

Python:

```python
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector = embeddings.embed_query(
    "Explain Kubernetes"
)

print(vector)
```

---

## 12. Vector Databases

Vector databases store embeddings and support similarity searches.

Examples:

- FAISS
- Chroma
- Pinecone
- Weaviate
- Milvus
- Qdrant

### Example: FAISS

Install:

```bash
uv add faiss-cpu
```

Python:

```python
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

documents = [
    "Kubernetes manages containers.",
    "Docker is used to build container images.",
    "Terraform is an infrastructure as code tool."
]

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_db = FAISS.from_texts(
    documents,
    embeddings
)

results = vector_db.similarity_search(
    "What is Kubernetes?",
    k=2
)

for result in results:
    print(result.page_content)
```

The vector database searches for text that is semantically similar to the query.

---

## 13. Retrievers

A retriever finds relevant documents based on a user query.

In simple terms:

- Vector store: Stores vectors and provides search operations.
- Retriever: Provides a common interface to retrieve relevant documents.

### Example

```python
retriever = vector_db.as_retriever(
    search_kwargs={"k": 2}
)

results = retriever.invoke(
    "Explain container orchestration"
)

for doc in results:
    print(doc.page_content)
```

The retriever returns documents that can be passed to an LLM.

---

## 14. RAG Using LangChain

RAG stands for **Retrieval-Augmented Generation**.

It combines document retrieval with LLM generation.

### Why do we need RAG?

An LLM may not know:

- Internal company documentation.
- Private project information.
- Recently updated documents.
- Organization-specific policies.

RAG retrieves relevant information from external knowledge sources and provides it to the LLM.

### RAG Architecture

```text
              Ingestion Pipeline

Documents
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


              Retrieval Pipeline

User Question
    |
    v
Retriever
    |
    v
Relevant Chunks
    |
    v
Prompt Template
    |
    v
LLM
    |
    v
Final Answer
```

### Simple RAG Example

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

prompt = ChatPromptTemplate.from_template("""
Answer the question using only the following context.

Context:
{context}

Question:
{question}

If the answer is not available in the context,
say that the information is not available.
""")

chain = prompt | llm | StrOutputParser()

response = chain.invoke({
    "context": "Kubernetes is a container orchestration platform.",
    "question": "What is Kubernetes?"
})

print(response)
```

This example demonstrates context-based generation. A complete RAG application connects a retriever to the prompt instead of manually supplying the context.

---

## 15. Tools and Function Calling

Tools allow an LLM to interact with external functions.

Examples:

- Calculator.
- Weather API.
- Database.
- Web search.
- Cloud infrastructure APIs.

### Example: Calculator Tool

```python
from langchain_core.tools import tool

@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

print(add_numbers.invoke({
    "a": 10,
    "b": 20
}))
```

Output:

```text
30
```

The function is now represented as a LangChain tool.

An LLM can be given this tool using model tool-binding capabilities. The model may request the tool, but the application or agent runtime executes it and returns the result.

---

## 16. Agents in LangChain

An agent is an LLM-powered system that can decide which tools to use to complete a task.

### Example

User:

```text
What is 100 + 200?
```

An agent may:

1. Understand the question.
2. Decide to use the calculator tool.
3. Call the calculator.
4. Receive the result.
5. Return the answer.

### Agent vs Chain

| Chain | Agent |
|---|---|
| Follows a predefined sequence | Can choose actions dynamically |
| Execution flow is defined | Execution flow depends on decisions |
| Suitable for predictable tasks | Suitable for tasks requiring tool selection |
| Usually simpler to control | Requires additional safeguards |

**Important:** An agent is not simply an LLM. It combines an LLM, tools, instructions and an execution loop.

---

## 17. Memory in LangChain

Memory helps conversational applications maintain context between interactions.

Example:

User:
```text
My name is Rahul.
```

User:
```text
What is my name?
```

A conversational application can use stored conversation history to answer.

### Types of Memory

| Type | Purpose |
|---|---|
| Short-term memory | Maintains context within a conversation or session |
| Long-term memory | Preserves selected information across sessions |

Modern LangChain applications often implement short-term conversation state through message history or LangGraph state, and long-term memory through persistent storage.

Memory is not automatically stored inside the LLM itself.

---

## 18. LangChain vs LangGraph

Both frameworks are part of the LangChain ecosystem, but they have different purposes.

| LangChain | LangGraph |
|---|---|
| Provides components for LLM applications | Provides orchestration for stateful workflows |
| Prompts, models, tools and retrievers | Nodes, edges, state and execution control |
| Useful for chains and integrations | Useful for complex agents and workflows |
| Can implement simple applications | Supports cycles and conditional execution |

### Simple Understanding

- LangChain: Components to build LLM applications.
- LangGraph: Framework to control how complex LLM applications execute.

---

## 19. LangChain Project Structure

A simple RAG application can use the following structure:

```text
langchain-rag-project/
│
├── main.py
├── config.py
├── requirements.txt
├── .env
│
├── data/
│   └── knowledge.pdf
│
├── loaders/
│   └── document_loader.py
│
├── embeddings/
│   └── embedding_model.py
│
├── vectorstore/
│   └── vector_db.py
│
├── retrieval/
│   └── retriever.py
│
└── prompts/
    └── templates.py
```

This structure separates different responsibilities and makes the application easier to maintain.

---

## 20. LangChain Best Practices

1. Use environment variables for API keys.
2. Use prompt templates instead of hardcoding repeated prompts.
3. Choose appropriate chunk sizes for your documents.
4. Use relevant embedding models.
5. Select a vector database based on your requirements.
6. Validate LLM outputs.
7. Handle API errors and rate limits.
8. Track token usage and application costs.
9. Evaluate RAG retrieval quality.
10. Use agents only when dynamic tool selection is needed.
11. Add access control before exposing tools.
12. Keep your dependencies updated and compatible.

---

## 21. Frequently Asked Interview Questions

**Q1. What is LangChain?**

LangChain is an open-source framework used to build applications powered by LLMs.

**Q2. Is LangChain an LLM?**

No. It is a framework that connects LLMs with prompts, tools, documents and other components.

**Q3. What is LCEL?**

LangChain Expression Language is used to connect components using expressions such as the pipe operator.

**Q4. What is the difference between a document loader and a text splitter?**

A document loader extracts content from a data source. A text splitter divides that content into smaller chunks.

**Q5. What are embeddings?**

Embeddings are numerical representations of text that capture semantic information.

**Q6. What is a retriever?**

A retriever finds relevant documents based on a query.

**Q7. What is the difference between a vector database and a retriever?**

A vector database stores and searches vectors. A retriever provides an interface to fetch relevant documents.

**Q8. What is the difference between a chain and an agent?**

A chain follows a predefined execution flow, whereas an agent can decide which tools to use dynamically.

**Q9. What is RAG?**

RAG retrieves relevant external information and provides it to an LLM to generate a context-aware answer.

**Q10. What is LangGraph?**

LangGraph is a framework for building stateful, controllable and multi-step LLM workflows and agents.

---

## 22. Learning Roadmap

Recommended order for learning LangChain:

- [ ] Understand LLM fundamentals.
- [ ] Understand prompting techniques.
- [ ] Learn Chat Models and Embedding Models.
- [ ] Learn Prompt Templates.
- [ ] Learn Output Parsers.
- [ ] Learn LCEL.
- [ ] Learn Document Loaders.
- [ ] Learn Text Splitters.
- [ ] Learn Embeddings.
- [ ] Learn Vector Databases.
- [ ] Learn Retrievers.
- [ ] Build a RAG application.
- [ ] Learn Tool Calling.
- [ ] Build an Agent.
- [ ] Learn LangGraph.
- [ ] Learn evaluation, tracing and production deployment.

---

## 23. Final Summary

LangChain provides building blocks to develop LLM-powered applications.

Remember the following:

- **Prompt Templates:** Define instructions.
- **Models:** Connect to LLMs.
- **Output Parsers:** Format responses.
- **Document Loaders:** Load external documents.
- **Text Splitters:** Split documents into chunks.
- **Embeddings:** Convert text into vectors.
- **Vector Stores:** Store and search vectors.
- **Retrievers:** Find relevant documents.
- **Chains:** Connect components in a predefined flow.
- **Tools:** Connect LLM applications to external functions.
- **Agents:** Decide which tools to use.
- **LangGraph:** Orchestrate complex, stateful workflows.

> **Remember:** LangChain helps us connect different components and build useful applications around LLMs instead of writing all the integration logic from scratch.

