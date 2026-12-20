
Here is a reference document covering the environment issue we resolved, the installation commands, and how to run your MCP server.

MCP Server – Environment & Execution Notes
Working configuration – 20 Dec 2026
1. Project structure
Your current setup:

F:\genai\
│
├── .venv\                         <-- Shared virtual environment
│
├── MCP\
│   └── Basic-Example-MCP\
│       ├── mcp_server.py          <-- MCP Server
│       └── client.ipynb           <-- MCP Client
│
├── langChain\
├── LLM-Calling\
├── prompting\
└── tools\
Important: You are using one shared virtual environment for multiple GenAI projects.

2. Python environment details
Component

Configuration

Operating system

Windows 11

Terminal

Git Bash (VS Code)

Python version

Python 3.11

Package manager

uv

Shared environment

F:\genai\.venv

MCP SDK

1.30.0

MCP framework

FastMCP

Transport

Streamable HTTP

3. MCP installation commands
Install MCP into the parent virtual environment:

uv pip install --python /f/genai/.venv/Scripts/python.exe "mcp[cli]<2"

Verify the installed package:

uv pip show --python /f/genai/.venv/Scripts/python.exe mcp

Test the FastMCP import:

/f/genai/.venv/Scripts/python.exe -c "from mcp.server.fastmcp import FastMCP; print('FastMCP working!')"

4. Important Python environment issue
This was the main issue we encountered.

Your Git Bash terminal showed:

(gen-ai)
But this did not mean it was using the parent environment.

The actual environment variable pointed to:

/f/genai/gen-ai/.venv
And which python returned:

/c/Users/Murthy/AppData/Local/Microsoft/WindowsApps/python
This was Windows Store Python, not your shared Python environment.

Lesson: Never rely only on the environment name shown in parentheses.

Always verify:

which python
python -c "import sys; print(sys.executable)"
echo $VIRTUAL_ENV

5. How to run your MCP server
Navigate to your MCP project:

cd /f/genai/MCP/Basic-Example-MCP

Run using the explicit Python executable:

/f/genai/.venv/Scripts/python.exe mcp_server.py

Verified working command
Expected server output:

INFO: Started server process
INFO: Waiting for application startup.
INFO: Application startup complete.
INFO: Uvicorn running on http://127.0.0.1:8000
MCP endpoint:

http://127.0.0.1:8000/mcp
Keep the server terminal open while the client is communicating with it.

6. MCP version compatibility
This is another important lesson.

Initially, we installed MCP 2.4.0.

Your code uses:

from mcp.server.fastmcp import FastMCP

This is the MCP SDK 1.x API.

MCP 2.x introduced breaking API changes, including renaming FastMCP to MCPServer.

Therefore, we installed:

uv pip install "mcp[cli]<2"

Our working version is:

mcp==1.30.0
Remember: When following MCP tutorials, check which SDK version the tutorial uses.

7. Common troubleshooting commands
Keep these commands handy.

Purpose

Command

Find Python

which python

Python executable

python -c "import sys; print(sys.executable)"

Check environment

echo $VIRTUAL_ENV

Check MCP package

uv pip show --python /f/genai/.venv/Scripts/python.exe mcp

Install MCP

uv pip install --python /f/genai/.venv/Scripts/python.exe "mcp[cli]<2"

Test FastMCP

python -c "from mcp.server.fastmcp import FastMCP"

For the last command, use the explicit Python path if the terminal is not correctly activated.

8. Current MCP architecture
client.ipynb

MCP Client – Python Notebook

mcp_server.py

FastMCP Server – Port 8000

10 registered Python tools

Addition, subtraction, multiplication, division, greeting, date, word count, uppercase, reverse text and temperature conversion.

9. Future learning roadmap
I suggest following this sequence:


MCP Server – FastMCP and tool registration.

MCP Client – Connect using Streamable HTTP.

Tool discovery – List all 10 available tools.

Tool execution – Call individual tools from the client.

LangChain MCP Adapters – Integrate MCP with LangChain.

LLM integration – Allow Gemini to select tools.

AI Agent + MCP – Build an intelligent application.
10. Three golden rules
Environment: Always verify which Python interpreter is running.

Dependencies: Install packages into the intended virtual environment.

Version compatibility: Check SDK versions before copying code from tutorials.

For now, continue using this working command:

/f/genai/.venv/Scripts/python.exe mcp_server.py

You can save these notes as MCP_Environment_Notes.md inside your F:\genai\MCP folder.
