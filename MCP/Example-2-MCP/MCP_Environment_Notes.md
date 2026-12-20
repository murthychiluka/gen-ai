# MCP Server – Environment & Execution Notes

**Working Configuration: 20 December 2026**

This document covers the Python environment configuration, MCP SDK installation, FastMCP setup, execution commands, troubleshooting steps, and future learning roadmap.

---

## 1. Project Structure

Current GenAI workspace:

```text
F:\genai\
│
├── .venv\                         # Shared virtual environment
│
├── MCP\
│   └── Basic-Example-MCP\
│       ├── mcp_server.py          # MCP Server
│       └── client.ipynb           # MCP Client
│
├── langChain\
├── LLM-Calling\
├── prompting\
└── tools\
```

**Important:** One shared virtual environment is used for multiple GenAI projects.

Benefits:
- Avoid creating multiple virtual environments.
- Reuse installed Python packages.
- Maintain a common development environment.

Note: Package upgrades in the shared environment can affect other projects.

---

## 2. Python Environment Details

| Component | Configuration |
|---|---|
| Operating System | Windows 11 |
| Terminal | Git Bash (VS Code) |
| Python Version | Python 3.11 |
| Package Manager | uv |
| Shared Environment | `F:\genai\.venv` |
| MCP SDK | 1.30.0 |
| MCP Framework | FastMCP |
| Transport | Streamable HTTP |
| MCP Server Port | 8000 |

### Shared Python Interpreter

Windows path:

```text
F:\genai\.venv\Scripts\python.exe
```

Git Bash path:

```text
/f/genai/.venv/Scripts/python.exe
```

---

## 3. MCP Installation Commands

### Install MCP SDK

Install MCP into the shared virtual environment:

```bash
uv pip install --python /f/genai/.venv/Scripts/python.exe "mcp[cli]<2"
```

### Verify installed package

```bash
uv pip show --python /f/genai/.venv/Scripts/python.exe mcp
```

Expected package details:

```text
Name: mcp
Version: 1.30.0
```

### Test FastMCP import

```bash
/f/genai/.venv/Scripts/python.exe -c "from mcp.server.fastmcp import FastMCP; print('FastMCP working!')"
```

Expected output:

```text
FastMCP working!
```

---

## 4. Important Python Environment Issue

This was the main issue encountered during MCP setup.

The Git Bash terminal displayed:

```text
(gen-ai)
```

However, this did not mean that the intended shared virtual environment was active.

### Actual environment details

The environment variable pointed to:

```text
/f/genai/gen-ai/.venv
```

The `which python` command returned:

```text
/c/Users/Murthy/AppData/Local/Microsoft/WindowsApps/python
```

This was Windows Store Python, not the intended shared Python interpreter.

### Important lesson

Never rely only on the environment name displayed in parentheses in Git Bash.

Always verify the actual Python interpreter.

### Environment verification commands

**1. Find Python executable**

```bash
which python
```

**2. Check Python interpreter**

```bash
python -c "import sys; print(sys.executable)"
```

**3. Check virtual environment**

```bash
echo $VIRTUAL_ENV
```

**4. Verify shared environment directly**

```bash
/f/genai/.venv/Scripts/python.exe -c "import sys; print(sys.executable)"
```

Expected:

```text
F:\genai\.venv\Scripts\python.exe
```

---

## 5. How to Run the MCP Server

Navigate to the MCP project folder:

```bash
cd /f/genai/MCP/Basic-Example-MCP
```

Start the MCP server using the explicit Python interpreter:

```bash
/f/genai/.venv/Scripts/python.exe mcp_server.py
```

### Verified working configuration

Expected server output:

```text
INFO: Started server process
INFO: Waiting for application startup.
INFO: Application startup complete.
INFO: Uvicorn running on http://127.0.0.1:8000
```

### MCP Endpoint

```text
http://127.0.0.1:8000/mcp
```

**Important:** Keep the server terminal open while the MCP client is communicating with it.

Use another VS Code terminal for the client notebook.

---

## 6. MCP Version Compatibility

This was another important issue encountered during installation.

Initially, MCP SDK version 2.4.0 was installed.

The existing server code uses:

```python
from mcp.server.fastmcp import FastMCP
```

This import belongs to the MCP SDK 1.x API.

MCP SDK 2.x introduced significant API changes, including changes to the FastMCP interface.

To maintain compatibility with the existing code, we installed MCP SDK 1.x:

```bash
uv pip install --python /f/genai/.venv/Scripts/python.exe "mcp[cli]<2"
```

Our working version:

```text
mcp==1.30.0
```

### Important lesson

When following MCP tutorials:

1. Check the MCP SDK version.
2. Check the import statements.
3. Check whether the tutorial uses FastMCP or a newer API.
4. Install a compatible SDK version before executing the code.

---

## 7. Common Troubleshooting Commands

Keep these commands handy for future reference.

| Purpose | Command |
|---|---|
| Find Python | `which python` |
| Check Python executable | `python -c "import sys; print(sys.executable)"` |
| Check environment | `echo $VIRTUAL_ENV` |
| Check MCP package | `uv pip show --python /f/genai/.venv/Scripts/python.exe mcp` |
| Install MCP | `uv pip install --python /f/genai/.venv/Scripts/python.exe "mcp[cli]<2"` |
| Test FastMCP | `/f/genai/.venv/Scripts/python.exe -c "from mcp.server.fastmcp import FastMCP; print('OK')"` |

**Note:** For Python commands, use the explicit interpreter path if the terminal is not correctly activated.

---

## 8. Current MCP Architecture

The current project contains two main components.

### MCP Server

File:

```text
mcp_server.py
```

Framework:

```text
FastMCP
```

Transport:

```text
Streamable HTTP
```

Port:

```text
8000
```

### MCP Client

File:

```text
client.ipynb
```

The client connects to the MCP server using:

```python
from langchain_mcp_adapters.client import MultiServerMCPClient
```

### Registered Python Tools

The server currently exposes 10 tools:

| No. | Tool | Purpose |
|---|---|---|
| 1 | `add_numbers` | Addition |
| 2 | `subtract_numbers` | Subtraction |
| 3 | `multiply_numbers` | Multiplication |
| 4 | `divide_numbers` | Division |
| 5 | `get_greeting` | Generate greeting |
| 6 | `get_current_date` | Get current date |
| 7 | `count_words` | Count words |
| 8 | `uppercase_text` | Convert text to uppercase |
| 9 | `reverse_text` | Reverse text |
| 10 | `celsius_to_fahrenheit` | Temperature conversion |

---

## 9. Future Learning Roadmap

Follow this sequence to understand MCP step by step.

### Stage 1: MCP Fundamentals

- Understand Model Context Protocol.
- Create an MCP server using FastMCP.
- Register Python functions using `@mcp.tool()`.
- Understand Streamable HTTP transport.

### Stage 2: MCP Client

- Connect to an MCP server.
- Use `MultiServerMCPClient`.
- Discover available tools.
- Execute individual tools.

### Stage 3: LangChain Integration

- Install LangChain MCP Adapters.
- Connect MCP with LangChain.
- Understand tool discovery and tool execution.
- Integrate an LLM such as Gemini or Groq.

### Stage 4: AI Agent + MCP

- Create an AI agent.
- Allow the LLM to select appropriate tools.
- Execute Python functions through MCP.
- Return tool results to the LLM.
- Build an intelligent application.

---

## 10. Three Golden Rules

### Rule 1: Python Environment

Always verify which Python interpreter is running.

Do not rely only on the virtual environment name displayed in Git Bash.

### Rule 2: Dependencies

Always install packages into the intended shared virtual environment.

Use:

```bash
uv pip install --python /f/genai/.venv/Scripts/python.exe package-name
```

### Rule 3: Version Compatibility

Check SDK versions before copying code from online tutorials.

Different MCP SDK versions can have different imports and APIs.

---

## 11. Most Important Working Command

For now, continue using this verified command to start your MCP server:

```bash
/f/genai/.venv/Scripts/python.exe mcp_server.py
```

Run it from the project directory:

```bash
cd /f/genai/MCP/Basic-Example-MCP
```

---

## 12. Final Learning Summary

The key concepts learned while setting up this environment:

- Python virtual environment management.
- Using `uv` to install dependencies.
- Understanding Python interpreter paths.
- MCP SDK version compatibility.
- Creating an MCP server using FastMCP.
- Running MCP over Streamable HTTP.
- Connecting MCP clients to servers.
- Preparing for LangChain MCP integration.

**Project Environment:** Windows 11 + Python 3.11 + uv + FastMCP + MCP SDK 1.30.0.

**Status:** Working MCP server configuration verified on 20 December 2026.
