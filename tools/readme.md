# LangChain Tool Calling with Weather API Integration

## 1. Introduction

In this example, we will understand how **LangChain Tool Calling works with an LLM and an external Weather API**.

We will create a Python function to get weather information for a given city and connect that function to an LLM using LangChain.

The LLM analyzes the user's question, decides whether a tool is required, selects the appropriate tool, and generates a tool call request.

Python executes the requested function, fetches weather information from the external API, and sends the result back to the LLM.

Finally, the LLM processes the weather information and generates a human-readable response.

### Technologies Used

- Python
- LangChain
- Groq LLM
- Weather API (wttr.in)
- Requests
- python-dotenv

---

## 2. Complete Tool Calling Workflow

```text
                    USER
                      |
                      v
          User asks a question
                      |
                      v
              INITIALIZE LLM
                      |
                      v
              CREATE PYTHON TOOL
                  @tool
               get_weather()
                      |
                      v
                 BIND TOOL
        llm.bind_tools([get_weather])
                      |
                      v
                FIRST INVOKE
      llm_with_tools.invoke(question)
                      |
                      v
             LLM ANALYZES QUESTION
                      |
                      v
           Does the LLM need a tool?
                      |
                     YES
                      |
                      v
              LLM SELECTS TOOL
                 get_weather
                      |
                      v
             GENERATES TOOL CALL
                      |
             +--------+---------+
             |                  |
             v                  v
          Tool Name          Arguments
         get_weather       city=Hyderabad
             |                  |
             +--------+---------+
                      |
                      v
              GENERATES TOOL ID
                call_abc123
                      |
                      v
           EXTRACT TOOL CALL REQUEST
         call = response.tool_calls[0]
                      |
                      v
              PYTHON EXECUTION
        get_weather.invoke(call["args"])
                      |
                      v
               WEATHER API CALL
                      |
                      v
                API RETURNS DATA
                      |
                      v
                PYTHON RESULT
                      |
                      v
              CREATE TOOLMESSAGE
                      |
             +--------+---------+
             |                  |
             v                  v
           Content          Tool Call ID
           Result            call["id"]
             |                  |
             +--------+---------+
                      |
                      v
                SECOND INVOKE
       Send question, response and
              ToolMessage
                      |
                      v
            SECOND LLM PROCESSING
                      |
                      v
         LLM UNDERSTANDS TOOL RESULT
                      |
                      v
          GENERATES NATURAL LANGUAGE
                 RESPONSE
                      |
                      v
               FINAL RESPONSE
                      |
                      v
                    USER
```

---

## 3. Step-by-Step Explanation

### Step 1: Import Required Libraries

```python
import requests
from dotenv import load_dotenv
from langchain.tools import tool
from langchain.messages import ToolMessage
from langchain.chat_models import init_chat_model
```

**Explanation:**

- `requests`: Communicates with external APIs.
- `load_dotenv`: Loads environment variables from the `.env` file.
- `tool`: Converts a normal Python function into a LangChain tool.
- `ToolMessage`: Sends the executed tool result back to the LLM.
- `init_chat_model`: Initializes the language model.

### Step 2: Load Environment Variables

```python
load_dotenv()
```

This loads the environment variables defined in the `.env` file.

We use environment variables to store API keys and other sensitive configuration details instead of directly writing them inside Python code.

### Step 3: Create a Python Tool

```python
@tool
def get_weather(city: str) -> dict:
    """Get current temperature, feels-like temperature and weather conditions."""

    url = f"https://wttr.in/{city}?format=j1"

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    data = response.json()
    current = data["current_condition"][0]

    return {
        "city": city,
        "temperature": current["temp_C"],
        "feels_like": current["FeelsLikeC"],
        "weather": current["weatherDesc"][0]["value"]
    }
```

**Explanation:**

Here, we create a normal Python function called `get_weather()`.

It accepts a city name as input and returns weather information.

**What is `@tool`?**

`@tool` is a LangChain decorator.

It converts a normal Python function into a LangChain tool so that an LLM can understand its purpose, input parameters, and how to request its execution.

**What happens inside the function?**

1. Accepts the city name.
2. Creates the Weather API URL.
3. Sends an HTTP request using `requests.get()`.
4. Receives weather information from the API.
5. Converts the API response into JSON.
6. Extracts temperature, feels-like temperature, and weather conditions.
7. Returns the result as a Python dictionary.

**Important:** Creating this tool does not automatically execute the Python function. It only makes the tool available for the LLM to use.

### Step 4: Initialize the LLM

```python
llm = init_chat_model(
    "openai/gpt-oss-20b",
    model_provider="groq",
    temperature=0
)
```

**Explanation:**

Here, we initialize the LLM using the Groq provider.

- `openai/gpt-oss-20b`: Model name.
- `model_provider="groq"`: Specifies the model provider.
- `temperature=0`: Makes responses more consistent and less random.

The LLM understands natural language and decides how to respond to user questions.

### Step 5: Bind the Tool to the LLM

```python
llm_with_tools = llm.bind_tools([get_weather])
```

**What is `bind_tools()`?**

`bind_tools()` connects the Python tool definition with the LLM.

It provides the LLM with information about the available tools, including:

- Tool name
- Tool description
- Input parameters
- Expected input structure

**Example:**

The LLM now knows that a tool called `get_weather` is available.

If the user asks about the current weather in Hyderabad, the LLM can select this tool.

**Important:** Binding a tool does not execute the Python function. It only makes the tool available to the LLM.

### Step 6: Ask a Question and Perform the First Invoke

```python
question = "What is the current weather in Hyderabad, comfortable to go outside?"

response = llm_with_tools.invoke(question)

print(response)
```

**What happens during the first invoke?**

This is the first interaction between the user and the LLM.

The LLM receives the user's question and analyzes it.

It understands that the user is asking about current weather conditions.

Since the `get_weather` tool is available, the LLM may decide to use it.

Instead of directly providing an answer, the LLM generates a tool-calling request.

**Important:**

The first invoke does not execute our Python weather function.

It only generates a tool call request when the LLM decides that a tool is needed.

### Step 7: Understanding `response.tool_calls`

```python
call = response.tool_calls[0]
```

**What is `tool_calls`?**

`tool_calls` is a property of the LLM response that contains the tool-calling requests generated by the LLM.

For example, the LLM may generate the following information:

```python
[
    {
        "name": "get_weather",
        "args": {
            "city": "Hyderabad"
        },
        "id": "call_abc123"
    }
]
```

Let's understand each element.

**1. Tool Name**

```python
call["name"]
```

Returns:

```text
get_weather
```

It tells us which tool the LLM wants to use.

**2. Arguments**

```python
call["args"]
```

Returns:

```python
{"city": "Hyderabad"}
```

It contains the input parameters required by the Python function.

**3. City Name**

```python
call["args"]["city"]
```

Returns:

```text
Hyderabad
```

It extracts the city name from the arguments.

**4. Tool Call ID**

```python
call["id"]
```

Example:

```text
call_abc123
```

The LLM generates a unique ID for the tool call request.

This ID helps identify which tool execution result belongs to which tool call.

**Remember:** The tool call ID is generated by the model/provider response. It is not manually created by Python.

### Step 8: Execute the Python Tool

```python
result = get_weather.invoke(call["args"])

print(result)
```

**What happens here?**

Now Python executes the actual weather function.

Let's understand the execution flow:

1. Python extracts the arguments from the LLM response.
2. It passes those arguments to `get_weather.invoke()`.
3. The weather function receives the city name.
4. The function calls the external Weather API.
5. The API returns the weather information.
6. Python extracts the required information.
7. The function returns the result.

**Example output:**

```python
{
    "city": "Hyderabad",
    "temperature": "24",
    "feels_like": "24",
    "weather": "Smoke"
}
```

The actual values depend on the live API response.

**Important Difference:**

| First Invoke | Python Tool Execution |
|---|---|
| LLM analyzes the question | Python executes the function |
| Selects the appropriate tool | Calls the Weather API |
| Generates tool call request | Returns actual weather data |
| Does not execute Python function | Executes Python function |

### Step 9: Create a ToolMessage

```python
tool_message = ToolMessage(
    content=str(result),
    tool_call_id=call["id"]
)
```

**Why do we need ToolMessage?**

After executing the Python function, we have received the weather information.

But the LLM does not automatically know the result returned by our Python function.

We need to send that result back to the LLM.

For this purpose, LangChain provides `ToolMessage`.

**Understanding the parameters:**

**1. content**

```python
content=str(result)
```

This contains the result returned by the Python function.

**2. tool_call_id**

```python
tool_call_id=call["id"]
```

This connects the tool result with the original tool call request.

For example:

```text
Original Tool Call ID: call_abc123

Tool Result ID:        call_abc123
```

Both IDs must match so the LLM can understand which tool call the result belongs to.

**Remember:** ToolMessage is used to communicate the executed tool result back to the LLM.

### Step 10: Perform the Second Invoke

```python
final_response = llm_with_tools.invoke([
    {"role": "user", "content": question},
    response,
    tool_message
])
```

**Why do we need a second invoke?**

During the first invoke, the LLM generated a tool call request.

Then Python executed the requested function and received the weather information.

Now we need the LLM to understand this result and generate a meaningful answer.

For this purpose, we perform the second invoke.

We send three things to the LLM:

**1. Original User Question**

```python
{"role": "user", "content": question}
```

This reminds the LLM what the user originally asked.

**2. First LLM Response**

```python
response
```

This contains the original tool call request generated by the LLM.

**3. ToolMessage**

```python
tool_message
```

This contains the actual result returned by Python.

The LLM receives all three messages and processes them together.

### Step 11: Generate the Final Response

```python
print("Final LLM Response:")
print(final_response.content)
```

Now the LLM understands:

- What the user asked.
- Which tool it requested.
- What result the Python function returned.

Based on this information, the LLM generates a natural-language response.

**Example final response:**

```text
The current temperature in Hyderabad is 24°C,
and it feels like 24°C.

The weather is smoky.

Please consider the visibility and air quality
before going outside.
```

The final response is generated by the LLM using the actual information returned by the Weather API.

---

## 4. Complete Python Code

Below is the complete example combining all the above steps.

```python
import requests
from dotenv import load_dotenv
from langchain.tools import tool
from langchain.messages import ToolMessage
from langchain.chat_models import init_chat_model

# Load environment variables
load_dotenv()

# STEP 1: Create Python Tool
@tool
def get_weather(city: str) -> dict:
    """Get current temperature, feels-like temperature and weather conditions."""

    url = f"https://wttr.in/{city}?format=j1"

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    data = response.json()
    current = data["current_condition"][0]

    return {
        "city": city,
        "temperature": current["temp_C"],
        "feels_like": current["FeelsLikeC"],
        "weather": current["weatherDesc"][0]["value"]
    }


# STEP 2: Initialize LLM
llm = init_chat_model(
    "openai/gpt-oss-20b",
    model_provider="groq",
    temperature=0
)


# STEP 3: Bind Tool to LLM
llm_with_tools = llm.bind_tools([get_weather])


# STEP 4: User Question
question = "What is the current weather in Hyderabad, comfortable to go outside?"


# STEP 5: First Invoke
response = llm_with_tools.invoke(question)

print("First LLM Response:")
print(response)


# STEP 6: Extract Tool Call
call = response.tool_calls[0]

print("Tool Name:", call["name"])
print("Arguments:", call["args"])
print("City:", call["args"]["city"])
print("Tool Call ID:", call["id"])


# STEP 7: Execute Python Tool
result = get_weather.invoke(call["args"])

print("Python Tool Result:")
print(result)


# STEP 8: Create ToolMessage
tool_message = ToolMessage(
    content=str(result),
    tool_call_id=call["id"]
)

print("Tool Message:")
print(tool_message)


# STEP 9: Second Invoke
final_response = llm_with_tools.invoke([
    {"role": "user", "content": question},
    response,
    tool_message
])


# STEP 10: Final Response
print("Final LLM Response:")
print(final_response.content)
```

**Note:** This example assumes the LLM returns one weather tool call. In production, check whether `response.tool_calls` contains a tool call before accessing index `0`. If multiple tool calls are returned, execute each one and send a matching ToolMessage for every call.

---

## 5. Important Concepts to Remember

| Concept | Meaning |
|---|---|
| `@tool` | Converts a Python function into a LangChain tool |
| `bind_tools()` | Makes tools available to the LLM |
| `invoke()` | Sends input to the LLM or executes a tool |
| `response` | Contains the first LLM response |
| `tool_calls` | Contains tool-calling requests generated by the LLM |
| `call["name"]` | Identifies the selected tool |
| `call["args"]` | Contains the tool input arguments |
| `call["id"]` | Identifies the tool call request |
| `get_weather.invoke()` | Executes the actual Python tool |
| `ToolMessage` | Sends the execution result back to the LLM |
| Second Invoke | Allows the LLM to process the tool result |
| `final_response.content` | Contains the final natural-language answer |

---

## 6. Real-World Understanding: Why Do We Need an LLM?

Consider the following question:

**User:** What is the current weather in Hyderabad? Is it comfortable to go outside?

Without an LLM, we need to manually write Python code to call the weather function and display the result.

But with an LLM, the process becomes more intelligent.

1. The user asks a question in natural language.
2. The LLM understands the user's intention.
3. The LLM identifies that current weather information is required.
4. It selects the `get_weather` tool.
5. It generates the required arguments.
6. Python executes the tool.
7. The Weather API returns the actual data.
8. The LLM interprets the returned information.
9. The LLM generates a meaningful answer.

**The main advantage of using an LLM is that users can communicate in natural language instead of manually calling different Python functions.**

---

## 7. Key Difference: Python Function vs LangChain Tool

| Normal Python Function | LangChain Tool |
|---|---|
| Created using `def` | Created using `@tool` |
| Called directly using function name | Can be executed using `.invoke()` |
| Python code executes the function | LLM can request the tool |
| No automatic LLM integration | Can be bound to an LLM |
| Does not automatically understand natural language | LLM can select it based on the user's question |

---

## 8. Final Understanding

- **Python Function:** Performs the actual task.
- **LangChain Tool:** Makes the Python function available in a tool-compatible format.
- **LLM:** Decides whether a tool is required and generates the tool call request.
- **Python Execution:** Executes the requested tool.
- **ToolMessage:** Sends the execution result back to the LLM.
- **Second Invoke:** Allows the LLM to process the tool result.
- **Final Response:** The LLM generates a natural-language answer for the user.

