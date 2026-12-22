# Conversational Memory in GenAI

## 1. What is Conversational Memory?

Conversational memory is the ability of an AI application to retain
information from previous interactions and use it when responding to
future questions.

For example:

1.  User: "My name is Murthy. I am learning LangChain."
2.  Assistant: "Nice! I can help you learn LangChain."
3.  User: "What is an LCEL chain?"
4.  Assistant: "Since you are learning LangChain, let me explain
    LCEL..."

The application retained the earlier conversation and supplied relevant
context to the LLM.

**Key idea:** Conversational memory is usually managed by the AI
application, not automatically stored as permanent memory inside the
LLM.

------------------------------------------------------------------------

## 2. Short-Term Memory

Short-term memory retains information within a conversation, session, or
thread.

Examples:

-   Previous questions and answers
-   Current task details
-   Recent instructions
-   Information mentioned earlier in the same conversation

A typical implementation uses conversation history and a session or
thread identifier.

### Example

A user asks:

1.  What is RAG?
2.  What is chunking?
3.  Why do we use embeddings?

The assistant can understand that the second and third questions relate
to the first because the application provides earlier messages as
context.

------------------------------------------------------------------------

## 3. Long-Term Memory

Long-term memory stores useful information so it can be retrieved across
multiple conversations or sessions.

Examples:

-   User preferences
-   Learning interests
-   Important project details
-   Previously established facts

For example, a user tells an AI application: "I am a DevOps engineer and
I am learning Agentic AI."

Several days later, the user asks: "Suggest a project for me."

The application can retrieve the previously stored information and use
it to make a relevant suggestion.

Possible storage technologies include PostgreSQL, MySQL, MongoDB, Redis,
and vector databases such as Chroma and Pinecone. Not every long-term
memory needs a vector database.

------------------------------------------------------------------------

## 4. Are Memories Stored Inside the LLM?

**Generally, no.** An LLM processes the input it receives and generates
an output. The AI application usually manages conversational memory
externally and supplies relevant information to the LLM when needed.

``` text
User
 |
 v
AI Application
 |-------------------------|
 |                         |
 v                         v
Short-Term Memory      Long-Term Memory
Conversation History  Persistent Store
 |                         |
 |                    Retrieve relevant
 |                    information
 |                         |
 |-----------+-------------|
             |
             v
       LLM receives
       question + context
             |
             v
       Generated response
```

The LLM receives memory as part of its input context. It does not
automatically retain that information permanently after the request
finishes.

**Important distinction:** An LLM may contain knowledge encoded in its
trained model parameters. That is different from conversational memory.

------------------------------------------------------------------------

## 5. Implementing Short-Term Memory with LangGraph

Modern LangChain agents can use LangGraph checkpointing to preserve
conversation state.

Example using `InMemorySaver`:

``` python
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.tools import tool

@tool
def get_weather(city: str) -> str:
    """Get weather for a city."""
    return f"{city}: 22°C"

# Assume llm is an initialized chat model.
checkpointer = InMemorySaver()

agent = create_agent(
    model=llm,
    tools=[get_weather],
    checkpointer=checkpointer
)

config = {
    "configurable": {
        "thread_id": "user_101"
    }
}

# First interaction
response1 = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "My name is Murthy"}
        ]
    },
    config=config
)

# Second interaction, using the same thread_id
response2 = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "What is my name?"}
        ]
    },
    config=config
)

print(response2["messages"][-1].content)
```

The agent can answer "Murthy" because the checkpointer preserves the
conversation state associated with `user_101`.

**Note:** `InMemorySaver` stores state in application memory. It is
useful for learning and testing, but the state is not durable across
application restarts. Production applications generally use a persistent
checkpointer, such as a database-backed implementation.

------------------------------------------------------------------------

## 6. Implementing Long-Term Memory

Long-term memory is typically stored separately from the current
conversation thread.

``` text
User information
      |
      v
Extract useful information
      |
      v
Store in database / memory store
      |
      v
New conversation
      |
      v
Retrieve relevant memories
      |
      v
Pass retrieved memory to LLM
      |
      v
Generate response
```

In LangGraph, long-term memory can be implemented using a Store. A
database-backed store can persist information across threads and
application restarts.

-   A **checkpointer** saves and restores the state of a conversation
    thread.
-   A **store** saves information that can be retrieved across different
    threads.

------------------------------------------------------------------------

## 7. Short-Term vs Long-Term Memory

  Feature             Short-Term Memory             Long-Term Memory
  ------------------- ----------------------------- -------------------------------
  Scope               Current conversation/thread   Across conversations
  Lifetime            Session or thread             Persistent
  Typical storage     Checkpointer                  Database or Store
  Example             Previous question             User preference
  Retrieval           Thread ID                     User ID, namespace, or search
  LangGraph concept   Checkpointer                  Store

------------------------------------------------------------------------

## 8. RAG vs Conversational Memory

RAG and conversational memory are related, but they are not the same.

  -----------------------------------------------------------------------
  RAG                                 Conversational Memory
  ----------------------------------- -----------------------------------
  Retrieves information from          Retrieves information from previous
  documents or knowledge sources      interactions or stored user facts

  Knowledge-oriented                  Conversation- or user-oriented

  Example: Company refund policy      Example: User's preferred
                                      explanation style
  -----------------------------------------------------------------------

They can be combined in one application.

### Example: College AI Assistant

-   **RAG:** Retrieves college policies, admission rules, and course
    information.
-   **Short-term memory:** Remembers the student's current conversation.
-   **Long-term memory:** Remembers relevant student preferences and
    previously established information.

------------------------------------------------------------------------

## 9. Production Considerations

1.  Use a stable thread identifier to keep each conversation's
    short-term state separate.
2.  Use a user identifier and appropriate namespace for long-term
    memories.
3.  Store only useful information; avoid saving every message as a
    permanent fact.
4.  Apply access controls so one user's memories cannot be retrieved by
    another user.
5.  Provide ways to correct or delete stored information.
6.  Manage context length by summarizing or trimming older conversation
    messages when appropriate.
7.  Choose persistent storage when memory must survive application
    restarts.
8.  Monitor retrieval quality and ensure retrieved memories are relevant
    to the current request.

------------------------------------------------------------------------

## 10. Key Takeaways

-   **Conversational memory** lets an AI application use information
    from earlier interactions.
-   **Short-term memory** is generally scoped to a conversation or
    thread.
-   **Long-term memory** persists useful information across
    conversations.
-   Memories are generally managed by the application and its storage
    layer, not permanently stored inside the LLM.
-   In LangGraph, a **checkpointer** is used for thread-level state,
    while a **Store** supports cross-thread long-term memory.
-   **RAG** retrieves external knowledge; conversational memory
    retrieves prior interaction context. Both can work together.

### Simple way to remember

> **Short-term memory = Remember this conversation.**
>
> **Long-term memory = Remember useful information across
> conversations.**
>
> **LLM = Uses the memory supplied by the application to generate a
> response.**

------------------------------------------------------------------------

## Further Reading

-   [LangChain
    documentation](https://python.langchain.com/docs/introduction/)
-   [LangGraph
    persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
-   [LangGraph
    memory](https://docs.langchain.com/oss/python/langgraph/add-memory)



    # Short-Term Memory vs Long-Term Memory in AI

## 1. Introduction

In AI applications, memory can be broadly classified into two types:

- **Short-term memory = RAM** (Temporary working memory)
- **Long-term memory = Database** (Persistent storage)

This is a useful analogy for understanding how AI applications manage conversation history and remember information.

## 2. Where Exactly Is Short-Term Memory Stored?

Short-term memory is generally maintained in the application's runtime memory or conversation state, not inside the LLM itself.

Consider a LangChain application:

```text
User
  |
  v
"My name is Murthy. I am learning LangChain."
  |
  v
AI Application (Python / LangChain)
  |
  +---- Short-Term Memory
  |       |
  |       +---- Name: Murthy
  |       +---- Learning: LangChain
  |       +---- Previous conversation messages
  |
  v
Conversation Context
  |
  v
LLM
  |
  v
Generates Response
```

**Important:** The application manages the memory and supplies relevant conversation history to the LLM.

The LLM processes the information it receives. It does not automatically retain previous conversations between independent requests.

## 3. Where Is Short-Term Memory Physically Stored?

It depends on the architecture of the application.

| Technology | Where short-term memory lives |
|---|---|
| Simple Python application | Python variables / objects |
| LangChain | Chat message history / memory implementation |
| LangGraph | Graph state, optionally persisted using a checkpointer |
| FastAPI application | Application state or external session store |
| Redis-based application | Redis temporary session data |

### Example 1: Python Application

```python
conversation_history = []

conversation_history.append({
    "role": "user",
    "content": "My name is Murthy"
})

conversation_history.append({
    "role": "assistant",
    "content": "Hello Murthy!"
})
```

Here, `conversation_history` is a Python list.

It resides in the Python process's RAM while the application is running.

**What happens if the application restarts?**

The Python list is lost unless the information is saved in persistent storage.

## 4. How Does LangChain Manage Short-Term Memory?

LangChain applications can maintain conversation history using message objects.

### Example 2: LangChain Chat History

```python
from langchain_core.messages import HumanMessage, AIMessage

chat_history = []

chat_history.append(
    HumanMessage(content="My name is Murthy")
)

chat_history.append(
    AIMessage(content="Hello Murthy!")
)
```

When the next question arrives:

```python
messages = chat_history + [
    HumanMessage(content="What is my name?")
]

response = llm.invoke(messages)

print(response.content)
```

### Execution Flow

1. User sends a message.
2. Application stores the message in `chat_history`.
3. Application receives the next question.
4. Previous messages are combined with the new question.
5. The complete message list is passed to the LLM.
6. LLM processes the context and generates the response.

The LLM can now answer "Murthy" because the application supplied the previous conversation.

**Important:** The LLM doesn't automatically remember previous conversations. Your application must provide the conversation context.

## 5. Short-Term vs Long-Term Memory Architecture

```text
                 USER CONVERSATION
                        |
                        v
                AI APPLICATION / AGENT
                        |
             +----------+----------+
             |                     |
             v                     v
      SHORT-TERM MEMORY      LONG-TERM MEMORY
             |                     |
             v                     v
       RAM / Graph State      Database
       Redis / Sessions       SQL / NoSQL
                              Vector Database
             |                     |
             +----------+----------+
                        |
                        v
                       LLM
                        |
                        v
                 GENERATED RESPONSE
```

### Comparison

| Feature | Short-Term Memory | Long-Term Memory |
|---|---|---|
| Analogy | RAM | Database |
| Purpose | Current conversation context | Persistent knowledge |
| Storage | Runtime state / session | SQL / NoSQL / Vector DB |
| Duration | Temporary or session-based | Persistent |
| Data | Recent conversation messages | Important facts and historical information |
| Access | Usually quick | Depends on storage and retrieval |
| Example | Current discussion | User preferences and previously learned facts |

## 6. Important Concept: LLM Context Window

There is another important concept: the **Context Window**.

Even though short-term memory is maintained by the application, the LLM has a context window.

Think of it this way:

- Application memory = RAM.
- LLM context window = Working space available to the LLM for processing input.
- Long-term memory = Database.

### Example

Suppose your application stores 1,000 conversation messages.

However, the LLM may receive only the latest 20 relevant messages because of context-window limitations.

The application can retrieve relevant information from its memory and pass it to the LLM.

The context window determines how much information the model can process in a single request.

## 7. Key Takeaways

1. Short-term memory is generally maintained by the AI application, not inside the LLM.
2. Python variables and objects can hold temporary conversation history.
3. LangChain supports maintaining conversation history through message objects and history implementations.
4. LangGraph supports short-term memory through graph state and checkpointers.
5. Long-term memory can be maintained using SQL, NoSQL or Vector Databases.
6. The application supplies relevant memory to the LLM during each request.
7. The LLM context window determines how much information it can process at once.

## 8. Final Understanding

| AI Concept | Real-World Analogy |
|---|---|
| Short-Term Memory | RAM |
| Long-Term Memory | Database |
| Context Window | Working space |
| AI Application | Operating system / Application logic |
| LLM | Processing engine |

**Remember:**

Short-term memory is not necessarily physically inside the LLM or GPU. It is usually maintained by the application, and relevant information is passed to the LLM with each request.

---

*Learning Notes: Generative AI | Agentic AI | LangChain | LangGraph | Memory Management*

