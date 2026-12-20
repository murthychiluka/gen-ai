# Employee Management AI Assistant – MCP + SQLite

## 1. Project Overview

This project demonstrates how to build an AI-powered Employee Management Assistant using:

- **Groq LLM** – Understands user questions and generates responses.
- **LangChain Agent** – Decides which tool to execute based on the user's request.
- **MCP Client** – Connects to the MCP server and discovers available tools.
- **FastMCP Server** – Exposes Python functions as MCP tools.
- **SQLite Database** – Stores and manages employee records locally.

Users can interact with the application using natural language instead of writing SQL queries.

**Example user request:**

"Add Murthy as an AWS DevOps Engineer with salary 85000."

The AI agent identifies the appropriate tool and inserts the employee record into SQLite.

## 2. Project Architecture

```text
                USER
                  |
                  v
             GROQ LLM
          (Natural Language)
                  |
                  v
          LANGCHAIN AGENT
       (Tool Selection / Decision)
                  |
                  v
             MCP CLIENT
          (Tool Discovery)
                  |
                  v
             MCP SERVER
              FastMCP
                  |
          -----------------
          |       |       |
          v       v       v
        INSERT   READ   UPDATE
                  |
                  v
             DELETE
                  |
                  v
           SQLITE DATABASE
              company.db
```

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastMCP | Creating MCP server and tools |
| LangChain | Agent orchestration |
| LangChain MCP Adapters | Connecting LangChain with MCP |
| Groq | LLM inference |
| SQLite | Local database |
| Jupyter Notebook | Client-side execution |
| python-dotenv | Managing environment variables |

## 4. Project Structure

```text
Example-3-DB/
│
├── mcp_server.py
│
├── db.ipynb
│
├── .env
│
└── company.db
```

- `mcp_server.py` – Defines MCP tools and connects to SQLite.
- `db.ipynb` – LangChain MCP client and AI agent.
- `.env` – Stores Groq API key.
- `company.db` – SQLite database created automatically.

## 5. MCP Server – FastMCP

The MCP server is created using FastMCP.

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "app_server",
    host="127.0.0.1",
    port=8001
)
```

Start the MCP server:

```python
mcp.run(transport="streamable-http")
```

Server URL:

```text
http://127.0.0.1:8001/mcp
```

**Important:** In MCP SDK 1.30.0, configure the host and port in the `FastMCP()` constructor.

## 6. Available MCP Tools

The server exposes five Python functions as MCP tools.

| Tool Name | Description | Database Operation |
|---|---|---|
| insert_employee | Add a new employee | INSERT |
| get_employees | Retrieve all employees | SELECT |
| get_employee_by_id | Retrieve employee by ID | SELECT |
| update_employee | Modify employee information | UPDATE |
| delete_employee | Remove employee by ID | DELETE |

These functions are registered using the `@mcp.tool()` decorator.

Example:

```python
@mcp.tool()
def insert_employee(name: str, role: str, salary: float):
    """Insert a new employee into SQLite database."""
    # Database insertion logic
```

## 7. MCP Client – LangChain

The client uses `MultiServerMCPClient` to connect to the MCP server.

```python
client = MultiServerMCPClient({
    "employee_services": {
        "transport": "streamable_http",
        "url": "http://127.0.0.1:8001/mcp"
    }
})
```

Discover available MCP tools:

```python
all_tools = await client.get_tools()

for tool in all_tools:
    print(tool.name)
```

The MCP client discovers the tools exposed by the server and makes them available to the LangChain agent.

## 8. LangChain Agent

The LangChain agent uses the Groq LLM to understand user requests and select the appropriate MCP tool.

```python
agent = create_agent(
    llm,
    all_tools,
    system_prompt="""
    You are an Employee Management AI Assistant.
    Use available SQLite tools to manage employee records.
    """
)
```

Example:

```python
question = "Can you list all employees from the database?"

response = await agent.ainvoke({
    "messages": [
        {"role": "user", "content": question}
    ]
})
```

The agent selects `get_employees` and retrieves records from SQLite.

## 9. Execution Steps

### Step 1: Activate / use the shared Python environment

This project reuses the shared environment:

```text
F:\genai\.venv
```

### Step 2: Install dependencies

```bash
uv pip install --python /f/genai/.venv/Scripts/python.exe "mcp[cli]<2" langchain langchain-groq langchain-mcp-adapters python-dotenv
```

SQLite is included with Python. No separate database server is required.

### Step 3: Configure .env

```env
GROQ_API_KEY=your_actual_groq_api_key
```

### Step 4: Start MCP Server

Open Terminal 1:

```bash
cd /f/genai/MCP/Example-3-DB

/f/genai/.venv/Scripts/python.exe mcp_server.py
```

Expected output:

```text
SQLite Employee Management MCP Server Started
INFO: Application startup complete.
INFO: Uvicorn running on http://127.0.0.1:8001
```

### Step 5: Start Jupyter Notebook

Open Terminal 2:

```bash
cd /f/genai/MCP/Example-3-DB

/f/genai/.venv/Scripts/python.exe -m jupyter lab
```

Open `db.ipynb`, select the shared `.venv` Python kernel and execute the notebook.

## 10. Test Scenarios

Try the following natural-language requests:

| User Request | Expected Tool |
|---|---|
| Add Murthy as AWS DevOps Engineer with salary 85000 | insert_employee |
| Add Ravi as Python Developer with salary 75000 | insert_employee |
| List all employees | get_employees |
| Show employee with ID 1 | get_employee_by_id |
| Update employee ID 1 salary to 95000 | update_employee |
| Delete employee with ID 2 | delete_employee |

For deletion, the application should request explicit user confirmation before executing the operation.

## 11. What I Learned from This Project

### A. MCP Fundamentals
- What is Model Context Protocol (MCP)?
- How to create an MCP server using FastMCP.
- How to expose Python functions as MCP tools using `@mcp.tool()`.
- How to use Streamable HTTP transport.
- How to configure server host, port and endpoint.

### B. MCP Client
- How to connect to an MCP server using `MultiServerMCPClient`.
- How to discover tools using `client.get_tools()`.
- How to make server-side Python functions available to an AI application.

### C. LangChain Agent
- How to initialize Groq LLM.
- How to create an AI agent using `create_agent`.
- How an agent understands user requests.
- How an agent selects and invokes appropriate tools.
- How to use asynchronous execution with `async` and `await`.

### D. Database Integration
- How to connect Python with SQLite.
- How to create database tables.
- How to perform CRUD operations.
- How to use parameterized SQL queries.
- How to retrieve database records and return JSON responses.

### E. End-to-End AI Application
- How to combine LLM, LangChain Agent, MCP Client, MCP Server and SQLite.
- How to interact with databases using natural language.
- How to build an AI-powered database assistant without installing a separate database server.

## 12. Key Learning – Complete Workflow

```text
1. User enters a natural-language question.
                  |
2. Groq LLM understands the question.
                  |
3. LangChain Agent decides which tool is needed.
                  |
4. MCP Client sends the tool request.
                  |
5. MCP Server executes the corresponding Python function.
                  |
6. Python function performs SQLite operation.
                  |
7. Database result is returned through MCP.
                  |
8. LangChain Agent receives the result.
                  |
9. LLM generates a user-friendly response.
```

## 13. Future Enhancements

- Add Streamlit UI for conversational interaction.
- Add chat history and conversational memory.
- Add employee search by name and role.
- Add input validation and error handling.
- Add authentication and authorization.
- Add confirmation workflows for database updates and deletions.
- Deploy the application on AWS EC2.

---

**Project:** Employee Management AI Assistant

**Architecture:** Groq + LangChain Agent + MCP + SQLite

**MCP Transport:** Streamable HTTP

**MCP Server Port:** 8001

**Database:** SQLite (`company.db`)

**Python Environment:** Shared environment at `F:\genai\.venv`
