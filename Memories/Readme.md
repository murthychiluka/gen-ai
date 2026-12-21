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
