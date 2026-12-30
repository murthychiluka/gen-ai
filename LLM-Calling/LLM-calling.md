# LLM Calling – Complete Practical Guide

## 1. What is LLM Calling?

LLM calling means sending a request (prompt) from an application to a Large Language Model (LLM) and receiving a generated response.

For example, consider a Python application where a user enters:

```text
What is Amazon EKS?
```

The application sends this prompt to an LLM provider such as OpenAI, Google Gemini, Anthropic Claude or Groq.

The LLM processes the request and returns a response.

### Basic architecture

```text
        USER
          |
          v
    Python Application
          |
          v
       LLM API
          |
          v
     LLM Provider
          |
          v
     LLM Response
          |
          v
    Python Application
          |
          v
        USER
```

There are multiple ways to communicate with an LLM:

1. Using an SDK (Software Development Kit).
2. Without an SDK (Direct REST API / HTTP request).
3. Using an LLM integration framework such as LangChain.
4. Using an orchestration framework such as LangGraph.

---

## 2. Different Ways of Calling an LLM

| Approach | Description | Example |
|---|---|---|
| Using SDK | Provider's official library | OpenAI Python SDK |
| Without SDK | Direct HTTP requests | Python `requests` |
| Using LangChain | Framework abstracts LLM integration | `ChatOpenAI` |
| Using LangGraph | Framework for stateful LLM workflows | StateGraph |

Let's understand each approach with practical Python examples.

---

# PART 1: Calling LLM Using SDK

## 3. What is an SDK?

SDK stands for Software Development Kit.

An SDK is a collection of libraries, functions and utilities provided by a service provider to make it easier for developers to interact with their services.

For example:

- OpenAI provides an OpenAI Python SDK.
- Google provides Google GenAI SDK.
- Anthropic provides an Anthropic Python SDK.

Instead of manually constructing HTTP requests, developers can use ready-made functions provided by the SDK.

### Example: OpenAI SDK

#### Step 1: Install the SDK

```bash
pip install openai
```

#### Step 2: Configure API key

Set your API key as an environment variable.

Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your-api-key"
```

Linux:

```bash
export OPENAI_API_KEY="your-api-key"
```

For persistent or production configurations, use a secure secret-management solution.

#### Step 3: Python code

Create `llm_sdk.py`.

```python
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI()

# Send request to LLM
response = client.responses.create(
    model="YOUR_MODEL_NAME",
    input="Explain Amazon EKS in simple terms."
)

# Print response
print(response.output_text)
```

Replace `YOUR_MODEL_NAME` with a model ID available to your API account.

### Understand the code

| Code | Explanation |
|---|---|
| `from openai import OpenAI` | Import OpenAI SDK |
| `OpenAI()` | Initialize the client |
| `client.responses.create()` | Send a request to the LLM |
| `model` | Specify which LLM to use |
| `input` | Provide the user prompt |
| `response.output_text` | Extract generated text |

### Execution flow

```text
Python Application
        |
        v
OpenAI Python SDK
        |
        v
OpenAI REST API
        |
        v
OpenAI LLM
        |
        v
Generated Response
        |
        v
Python Application
```

**Important:** Even when using an SDK, communication generally happens through an API. The SDK internally handles HTTP communication, authentication headers, request serialization and response parsing.

---

## 4. Calling Google Gemini Using SDK

Google provides the Google GenAI SDK for interacting with Gemini models.

### Step 1: Install the SDK

```bash
pip install google-genai
```

### Step 2: Configure API key

Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="your-api-key"
```

### Step 3: Python code

Create `gemini_sdk.py`.

```python
from google import genai
import os

# Initialize Gemini client
client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

# Send prompt
response = client.models.generate_content(
    model="YOUR_GEMINI_MODEL",
    contents="Explain Kubernetes in simple terms."
)

# Print response
print(response.text)
```

### What happens internally?

1. Python application initializes the Gemini SDK.
2. Application provides a prompt.
3. SDK constructs the API request.
4. Request is sent to Google's Gemini API.
5. Gemini processes the prompt.
6. Response is returned to the application.

---

# PART 2: Calling LLM Without SDK

## 5. What does calling an LLM without SDK mean?

It means communicating directly with the LLM provider's REST API using HTTP requests.

Instead of importing a provider-specific Python SDK, we use a general-purpose HTTP library such as:

- Python `requests`
- Python `httpx`
- JavaScript `fetch`
- cURL
- Postman

We manually construct the HTTP request, provide authentication headers, send JSON payloads and process the response.

### Example: OpenAI without SDK

#### Step 1: Install requests

```bash
pip install requests
```

#### Step 2: Configure API key

```powershell
$env:OPENAI_API_KEY="your-api-key"
```

#### Step 3: Python code

Create `llm_without_sdk.py`.

```python
import requests
import os

# API endpoint
url = "https://api.openai.com/v1/responses"

# Authentication headers
headers = {
    "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
    "Content-Type": "application/json"
}

# Request payload
payload = {
    "model": "YOUR_MODEL_NAME",
    "input": "Explain Amazon EKS in simple terms."
}

# Send HTTP POST request
response = requests.post(
    url,
    headers=headers,
    json=payload,
    timeout=60
)

# Check HTTP response
response.raise_for_status()

# Extract response
data = response.json()

print(data)
```

The response contains structured output items. For this particular Responses API example, you can extract the generated text as follows:

```python
for item in data.get("output", []):
    if item.get("type") == "message":
        for content in item.get("content", []):
            if content.get("type") == "output_text":
                print(content["text"])
```

### Understand the HTTP request

An HTTP request generally contains four important elements:

**1. Endpoint**

The API URL to which the request is sent.

```text
https://api.openai.com/v1/responses
```

**2. Headers**

Headers contain authentication and content information.

```python
headers = {
    "Authorization": "Bearer API_KEY",
    "Content-Type": "application/json"
}
```

**3. Payload**

Payload contains the model name and user prompt.

```python
payload = {
    "model": "YOUR_MODEL_NAME",
    "input": "What is AWS?"
}
```

**4. HTTP Method**

We use POST because we are submitting a request to generate a response.

```python
requests.post(url, headers=headers, json=payload)
```

### Execution flow without SDK

```text
Python Application
        |
        v
Python Requests Library
        |
        v
HTTP POST Request
        |
        v
LLM REST API
        |
        v
LLM Provider
        |
        v
JSON Response
        |
        v
Python Application
```

**Important:** Without an SDK, you are responsible for constructing the request and handling the response, authentication, errors, timeouts and retries.

---

## 6. Calling an LLM Using cURL

We can also call an LLM directly from the terminal without writing Python code.

Example using OpenAI:

```bash
curl https://api.openai.com/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "YOUR_MODEL_NAME",
    "input": "Explain Docker in simple terms."
  }'
```

This is useful for:
- Testing API connectivity.
- Debugging authentication.
- Testing API endpoints.
- Understanding request and response structures.

The same request can also be tested through Postman.

---

# PART 3: Calling LLM Using LangChain

## 7. What is LangChain?

LangChain is a framework that simplifies the development of LLM-powered applications.

Instead of writing provider-specific integration code for every application, LangChain provides a common interface for working with different LLM providers.

For example:

- OpenAI
- Google Gemini
- Anthropic Claude
- Other supported model providers

### Step 1: Install packages

For OpenAI:

```bash
pip install langchain langchain-openai
```

### Step 2: Configure API key

```powershell
$env:OPENAI_API_KEY="your-api-key"
```

### Step 3: Python code

```python
from langchain_openai import ChatOpenAI

# Initialize LLM
llm = ChatOpenAI(
    model="YOUR_MODEL_NAME",
    temperature=0.3
)

# Send prompt
response = llm.invoke(
    "Explain AWS EKS in simple terms."
)

# Print response
print(response.content)
```

### What happens internally?

```text
Python Application
        |
        v
     LangChain
        |
        v
  Provider Integration
        |
        v
    OpenAI API
        |
        v
       LLM
        |
        v
     Response
```

LangChain handles much of the provider-specific integration and provides a consistent interface.

### Why use LangChain?

It provides additional functionality such as:

- Prompt templates.
- Chains.
- Output parsers.
- Document loaders.
- Text splitters.
- Vector store integrations.
- Retrieval-Augmented Generation (RAG).
- Tool integrations.

---

# PART 4: Calling LLM Using LangGraph

## 8. What is LangGraph?

LangGraph is a framework for building stateful, multi-step LLM workflows and agentic applications.

While a simple LLM call sends a prompt and receives a response, LangGraph allows us to build workflows involving multiple steps, conditional execution, agents and human approval.

### Example: Simple LLM call using LangGraph

#### Install packages

```bash
pip install langgraph langchain-openai
```

#### Python code

```python
from typing import TypedDict
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

# Initialize LLM
llm = ChatOpenAI(
    model="YOUR_MODEL_NAME",
    temperature=0
)

# Define state
class AgentState(TypedDict):
    question: str
    answer: str

# Define node
def call_llm(state: AgentState):

    response = llm.invoke(state["question"])

    return {
        "answer": response.content
    }

# Create graph
graph = StateGraph(AgentState)

# Add node
graph.add_node("llm_call", call_llm)

# Define workflow
graph.add_edge(START, "llm_call")
graph.add_edge("llm_call", END)

# Compile graph
app = graph.compile()

# Execute graph
result = app.invoke({
    "question": "What is Amazon EKS?"
})

print(result["answer"])
```

### Execution flow

```text
       USER QUESTION
             |
             v
       LANGGRAPH
             |
             v
         LLM NODE
             |
             v
         LLM API
             |
             v
       LLM RESPONSE
             |
             v
        END NODE
```

**Key difference:** LangGraph provides workflow orchestration. It does not replace the underlying LLM API or SDK.

---

# PART 5: SDK vs Without SDK vs LangChain vs LangGraph

## 9. Comparison

| Feature | SDK | Without SDK | LangChain | LangGraph |
|---|---|---|---|---|
| Communication | Provider SDK | Direct HTTP | Provider integration | Usually through LangChain or other integrations |
| HTTP handling | SDK handles it | Developer handles it | Integration handles it | Depends on underlying integration |
| Complexity | Low | Medium | Low to medium | Medium to high |
| Provider abstraction | Usually provider-specific | Manually implemented | Supported integrations | Supported integrations |
| Prompt templates | Manual | Manual | Built-in | Can use LangChain |
| RAG support | Build separately | Build separately | Integrations available | Can orchestrate RAG |
| Workflow orchestration | Application code | Application code | Chains | State graphs |
| Best suited for | Direct API calls | Learning and custom integration | LLM applications | Complex agentic workflows |

### Which approach should we choose?

- **SDK:** When you want straightforward integration with a particular LLM provider.
- **Without SDK:** When you want to understand HTTP communication or need custom API integration.
- **LangChain:** When you want reusable components for building LLM applications and RAG.
- **LangGraph:** When you need stateful workflows, multiple agents, conditional execution and human-in-the-loop processes.

---

# PART 6: Important Concepts in LLM API Calling

## 10. API Key

An API key is a credential used to authenticate your application with the LLM provider.

Example:

```python
client = OpenAI(
    api_key="YOUR_API_KEY"
)
```

However, avoid hardcoding API keys in source code.

Prefer environment variables or a secret manager.

---

## 11. Model Name

The model parameter specifies which LLM should process the request.

Example:

```python
response = client.responses.create(
    model="YOUR_MODEL_NAME",
    input="What is Kubernetes?"
)
```

Different models can have different:
- Capabilities.
- Context windows.
- Response speeds.
- Pricing.
- Supported input/output formats.

---

## 12. Temperature

Temperature controls the randomness of generated responses.

- Lower temperature: More predictable responses.
- Higher temperature: More varied and creative responses.

Example:

```python
llm = ChatOpenAI(
    model="YOUR_MODEL_NAME",
    temperature=0.2
)
```

The supported range and behaviour depend on the model and API.

---

## 13. System, Developer and User Messages

Many conversational APIs support different message roles.

### System / Developer Instructions

These provide instructions that guide the model's behaviour.

Example:

```text
You are an experienced DevOps engineer.
Explain technical concepts in simple terms.
```

### User Message

This contains the actual question from the user.

```text
What is Kubernetes?
```

### Assistant Message

This contains the response generated by the LLM.

Example:

```text
Kubernetes is a container orchestration platform...
```

Example using Chat Completions:

```python
from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="YOUR_MODEL_NAME",
    messages=[
        {
            "role": "developer",
            "content": "You are an experienced DevOps engineer."
        },
        {
            "role": "user",
            "content": "Explain Kubernetes."
        }
    ]
)

print(response.choices[0].message.content)
```

**Note:** The Responses API is the primary API for new OpenAI integrations. Chat Completions remains available and is useful for understanding role-based message structures.

---

## 14. Context Window

The context window represents the amount of information a model can process in a single request.

It includes relevant input and output tokens, subject to the model's limits.

For example:

```text
System instructions
       +
Conversation history
       +
Current user prompt
       +
Other context (e.g. RAG documents)
       |
       v
      LLM
       |
       v
   Generated response
```

If the conversation becomes too large, the application may need to summarize or truncate older context.

---

## 15. Max Output Tokens

This controls or limits how many tokens the model can generate in its response, depending on the API and model.

Example:

```python
response = client.responses.create(
    model="YOUR_MODEL_NAME",
    input="Explain Terraform.",
    max_output_tokens=300
)
```

---

## 16. Streaming vs Non-Streaming

### Non-Streaming

The application waits until the complete response is generated.

```text
User Prompt
    |
    v
LLM Processing
    |
    v
Complete Response
    |
    v
Display to User
```

Example:

```python
response = client.responses.create(
    model="YOUR_MODEL_NAME",
    input="Explain Docker."
)

print(response.output_text)
```

### Streaming

The model's output is delivered progressively as it is generated.

```text
User Prompt
    |
    v
LLM Processing
    |
    v
Token 1
    |
    v
Token 2
    |
    v
Token 3
    |
    v
Display progressively
```

Example:

```python
from openai import OpenAI

client = OpenAI()

stream = client.responses.create(
    model="YOUR_MODEL_NAME",
    input="Explain Kubernetes.",
    stream=True
)

for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
```

**Advantages of streaming:**
- Faster perceived response time.
- Better user experience.
- Useful for chat applications.
- Users can start reading before the full response is ready.

---

## 17. Synchronous vs Asynchronous LLM Calls

### Synchronous Call

The application waits for the current LLM request to finish before proceeding.

```python
response = client.responses.create(
    model="YOUR_MODEL_NAME",
    input="Explain AWS."
)
```

### Asynchronous Call

The application can use asynchronous I/O to handle other tasks while waiting for the LLM response.

```python
import asyncio
from openai import AsyncOpenAI

async def main():

    client = AsyncOpenAI()

    response = await client.responses.create(
        model="YOUR_MODEL_NAME",
        input="Explain Kubernetes."
    )

    print(response.output_text)

asyncio.run(main())
```

### Comparison

| Synchronous | Asynchronous |
|---|---|
| Blocking execution | Non-blocking I/O while awaiting |
| Simpler to understand | Requires async/await |
| Suitable for simple applications | Useful for concurrent API calls |
| One request can block the calling thread | Other tasks can progress during the wait |

---

# PART 7: Error Handling and Best Practices

## 18. Common LLM API Errors

| Error | Possible reason | Solution |
|---|---|---|
| 400 Bad Request | Invalid request parameters | Validate payload |
| 401 Unauthorized | Invalid API key | Check credentials |
| 403 Forbidden | Insufficient permission | Check access |
| 404 Not Found | Incorrect endpoint or model | Verify API endpoint/model |
| 429 Too Many Requests | Rate limit or quota exceeded | Retry appropriately or check quota |
| 500 Internal Server Error | Provider-side error | Retry with backoff |
| Timeout | Slow response or network issue | Configure timeout and retry |

### Example: Error handling using SDK

```python
from openai import OpenAI, APIConnectionError, APIStatusError, RateLimitError

client = OpenAI()

try:

    response = client.responses.create(
        model="YOUR_MODEL_NAME",
        input="Explain AWS."
    )

    print(response.output_text)

except RateLimitError:
    print("Rate limit or quota issue.")

except APIConnectionError:
    print("Unable to connect to the API.")

except APIStatusError as e:
    print(f"API error: {e.status_code}")

except Exception as e:
    print(f"Unexpected error: {e}")
```

### Best Practices

1. Never hardcode API keys.
2. Use environment variables or secret managers.
3. Configure appropriate timeouts.
4. Implement retries with exponential backoff for transient errors.
5. Handle rate limits.
6. Monitor token usage and API costs.
7. Log errors without exposing sensitive prompts or credentials.
8. Validate LLM responses before using them in downstream systems.
9. Use appropriate models for the task.
10. Implement request tracing and monitoring in production.

---

# PART 8: Real-World DevOps Example

## 19. Building an AI-Powered DevOps Assistant

Imagine developing an AI assistant that can analyse application logs.

### User prompt

```text
Analyse the following application error:

Connection refused at port 8080.
```

### Architecture

```text
             USER
               |
               v
       Python FastAPI App
               |
               v
          LLM SDK
               |
               v
          LLM API
               |
               v
          LLM MODEL
               |
               v
        Generated Analysis
               |
               v
        Python Application
               |
               v
        Display Result
```

### Example implementation

```python
from openai import OpenAI

client = OpenAI()

def analyse_logs(logs):

    prompt = f"""
    You are an experienced DevOps engineer.

    Analyse the following application logs.

    Identify:
    1. Possible root cause.
    2. Troubleshooting steps.
    3. Recommended solution.

    Logs:
    {logs}
    """

    response = client.responses.create(
        model="YOUR_MODEL_NAME",
        input=prompt
    )

    return response.output_text


logs = "Connection refused at port 8080."

result = analyse_logs(logs)

print(result)
```

### Possible response

```text
Root Cause:
The application is unable to establish a connection
to the service listening on port 8080.

Possible reasons:
1. Application service is not running.
2. Incorrect port configuration.
3. Firewall or network restrictions.
4. Incorrect Kubernetes service configuration.

Troubleshooting:
1. Check application pod status.
2. Verify container port.
3. Check Kubernetes service endpoints.
4. Review application logs.
```

This is a basic LLM-powered application. It does not independently inspect your infrastructure; you would need to integrate appropriate tools or data sources to retrieve real operational information.

---

# PART 9: Interview Questions and Answers

## 20. LLM Calling Interview Questions

### Q1. What is LLM calling?

LLM calling means sending prompts or requests from an application to a Large Language Model through an API and receiving generated responses.

### Q2. What is an SDK?

SDK stands for Software Development Kit. It provides libraries and functions that simplify communication with a service or API.

### Q3. What is the difference between calling an LLM with and without an SDK?

With an SDK, the provider's library handles much of the API communication.

Without an SDK, the developer constructs HTTP requests manually, including headers, authentication, payloads and response handling.

### Q4. Does using an SDK mean we are not using an API?

No. The SDK generally communicates with the provider's API internally. It simply abstracts the low-level HTTP implementation.

### Q5. What is a REST API?

REST API is an architectural style for communication between applications using HTTP methods such as GET, POST, PUT and DELETE.

### Q6. Why do we use POST when calling an LLM?

POST is commonly used to submit prompts and request generation from the model.

### Q7. What is an API key?

An API key is a credential used to authenticate an application when accessing an API.

### Q8. What is the difference between an API endpoint and an API key?

- Endpoint: Where the request is sent.
- API key: Used to authenticate the request.

### Q9. What is the payload?

Payload is the data sent in an API request, usually containing the model name, prompt and other configuration parameters.

### Q10. What is the difference between streaming and non-streaming?

Non-streaming returns the completed response, whereas streaming delivers response content progressively.

### Q11. What is the difference between synchronous and asynchronous calls?

Synchronous execution waits for the operation to complete. Asynchronous execution allows other tasks to progress while waiting for an I/O operation.

### Q12. What is LangChain?

LangChain is a framework that simplifies building LLM applications through reusable integrations and components.

### Q13. What is LangGraph?

LangGraph is a framework for building stateful and multi-step LLM workflows, including agentic workflows.

### Q14. Does LangChain replace the LLM provider?

No. LangChain integrates with LLM providers; the actual model still runs through the provider's infrastructure or another configured model backend.

### Q15. What is the purpose of temperature?

Temperature controls the randomness and variability of model responses.

### Q16. What happens if an API key is invalid?

The API generally returns an authentication error, commonly HTTP 401.

### Q17. What happens when an API rate limit is exceeded?

The API may return HTTP 429. The application should handle this using appropriate retry and backoff strategies, while also checking quota and usage limits.

### Q18. Can we call multiple LLM providers from the same Python application?

Yes. We can integrate multiple providers using their SDKs, direct HTTP requests or frameworks such as LangChain.

### Q19. What is the difference between an LLM API call and RAG?

A normal LLM API call sends a prompt directly to a model. RAG retrieves relevant external information and includes it in the model's context before generating a response.

### Q20. Why should we use LangGraph instead of a simple LLM call?

LangGraph is useful when an application needs multiple processing steps, shared state, conditional routing, retries, multiple agents or human approval.

---

# PART 10: Quick Revision

## 21. Important Terminology

| Term | Meaning |
|---|---|
| LLM | Large Language Model |
| API | Application Programming Interface |
| SDK | Software Development Kit |
| REST | Representational State Transfer |
| HTTP | Hypertext Transfer Protocol |
| Endpoint | API destination URL |
| API Key | Authentication credential |
| Payload | Data sent in the request |
| Headers | Request metadata |
| JSON | JavaScript Object Notation |
| POST | HTTP method commonly used to submit generation requests |
| Token | Unit of text processed by an LLM |
| Temperature | Controls response variability |
| Context Window | Model's input/output context capacity |
| Streaming | Progressive response delivery |
| RAG | Retrieval-Augmented Generation |
| LangChain | LLM application development framework |
| LangGraph | Stateful workflow orchestration framework |

## 22. Final Takeaways

Remember these important points:

1. LLM calling means communicating with a model through an API.
2. SDK provides an easier way to interact with provider APIs.
3. Without SDK, we can use HTTP requests directly.
4. SDK does not eliminate API communication.
5. REST API requests generally contain endpoint, headers, method and payload.
6. API keys are used for authentication.
7. LangChain provides reusable LLM integration components.
8. LangGraph provides stateful workflow orchestration.
9. Streaming delivers responses progressively.
10. Asynchronous calls help handle concurrent I/O operations.
11. Error handling, security and token-cost monitoring are essential in production.

### One-line interview answer

"An application can communicate with an LLM either through a provider's SDK or by directly invoking its REST API using HTTP requests. Frameworks such as LangChain simplify model integration, while LangGraph helps orchestrate complex, stateful LLM workflows."

---

## 23. Official Documentation and References

### OpenAI
- [OpenAI API Documentation](https://developers.openai.com/api/docs)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [OpenAI SDK and API calling methods](https://developers.openai.com/api/docs/libraries)

### Google Gemini
- [Google GenAI SDK](https://googleapis.github.io/python-genai/)
- [Gemini API Documentation](https://ai.google.dev/gemini-api/docs)

### LangChain and LangGraph
- [LangChain Documentation](https://docs.langchain.com/)
- [LangGraph Documentation](https://docs.langchain.com/oss/python/langgraph/overview)

### Python HTTP Libraries
- [Requests Documentation](https://requests.readthedocs.io/)
- [HTTPX Documentation](https://www.python-httpx.org/)

---

**Recommended hands-on exercise:**

Build the same small application, "Explain AWS EKS", using three approaches:

1. OpenAI SDK.
2. Direct REST API using Python Requests.
3. LangChain using ChatOpenAI.

Compare the amount of code, authentication, request construction and response extraction. This is one of the best ways to understand what each layer actually does.
