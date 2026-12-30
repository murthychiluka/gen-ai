# Model Context Protocol (MCP) – Complete Learning Guide

## 1. What is MCP?

**MCP (Model Context Protocol)** is an open standard that allows AI applications (LLMs) to communicate with external tools, applications, databases, and services in a standardized way.

In simple terms:

MCP acts like a **USB connector for AI applications**. Just as USB provides a standard way to connect different devices to a computer, MCP provides a standard way for AI applications to connect with different external systems.

For example, an AI assistant can use MCP to:
- Retrieve information from a database.
- Read and write files.
- Search GitHub repositories.
- Interact with AWS services.
- Query monitoring systems.
- Access external APIs.

Without MCP, developers often need to build separate integrations for every AI application and external service.

With MCP, applications can use a common communication protocol.

---

## 2. Why do we need MCP?

Consider a scenario where you build an AI-powered DevOps assistant.

You want your assistant to:
1. Check EC2 instance status.
2. Retrieve Kubernetes pod information.
3. Read application logs.
4. Check GitHub repositories.
5. Execute approved operational tasks.

Without MCP, you may need to create individual integrations for each system.

MCP standardizes how the AI application discovers and communicates with these capabilities.

### Without MCP

```text
        AI Application
              |
     ---------------------
     |        |          |
   AWS API  GitHub API  Database API
     |        |          |
   Custom   Custom      Custom
 Integration Integration Integration
```

### With MCP

```text
             AI Application
              (MCP Host)
                   |
          -------------------
          |        |        |
       MCP       MCP      MCP
       Client    Client   Client
          |        |        |
       AWS MCP  GitHub MCP Database MCP
       Server   Server     Server
          |        |        |
         AWS    GitHub   Database
```

The AI application communicates with MCP servers using a standardized protocol.

---

## 3. MCP Architecture – Three Main Components

MCP architecture consists of three primary components:

### 3.1 MCP Host

The Host is the AI application that the user interacts with.

Examples:
- Claude Desktop
- VS Code with MCP support
- Other AI-powered applications

Responsibilities:
- Provides the user interface.
- Manages MCP client connections.
- Coordinates interactions between the LLM and MCP servers.
- Handles user permissions and security.

### 3.2 MCP Client

The MCP Client is responsible for establishing and maintaining communication with an MCP server.

Responsibilities:
- Establishes connections.
- Performs capability negotiation.
- Sends requests to MCP servers.
- Receives responses.

An MCP Host can manage multiple MCP clients.

Typically, each client maintains a connection with a particular MCP server.

### 3.3 MCP Server

An MCP Server exposes capabilities to an AI application.

These capabilities can include:
- Tools
- Resources
- Prompts

Examples:
- GitHub MCP Server
- Filesystem MCP Server
- PostgreSQL MCP Server
- AWS MCP Server

An MCP server can be a local process or a remotely hosted service.

---

## 4. MCP Architecture Diagram

```text
             USER
               |
               v
        +--------------+
        |   MCP HOST   |
        | AI Assistant |
        +--------------+
               |
        +--------------+
        | MCP CLIENT   |
        +--------------+
               |
         MCP Protocol
               |
        +--------------+
        |  MCP SERVER  |
        +--------------+
               |
       -------------------
       |        |        |
       v        v        v
     Tools   Resources  Prompts
       |        |        |
       v        v        v
     APIs    Database  Templates
     AWS     Files     Instructions
     GitHub
```

---

## 5. Three Important MCP Server Capabilities

MCP servers can expose three important capabilities:

### 5.1 Tools

Tools allow the AI application to perform actions.

Examples:
- Create an EC2 instance.
- Restart a Kubernetes deployment.
- Query a database.
- Create a GitHub issue.
- Execute a Python function.

Think of tools as functions that the AI can discover and request to execute.

Example:

```python
def get_ec2_instances():
    """
    Retrieve EC2 instance information.
    """
    return [
        {
            "instance_id": "i-123456",
            "state": "running"
        }
    ]
```

The MCP server can expose this functionality as a tool.

### 5.2 Resources

Resources provide contextual information to an AI application.

Examples:
- Application configuration files.
- Database records.
- Kubernetes configuration.
- Documentation.
- Log files.

Think of resources as information that the AI can read.

Example resource:

```text
file:///app/config.yaml
```

An MCP client can request the contents of this resource from the server.

### 5.3 Prompts

Prompts are reusable prompt templates exposed by an MCP server.

They help standardize common AI workflows.

Examples:
- Generate a Kubernetes deployment manifest.
- Analyse application logs.
- Review Python code.
- Generate a Terraform configuration.

Example:

```text
Prompt name: analyse_logs

Arguments:
- application_name
- environment
- log_data

Purpose:
Analyse application logs and identify
potential errors and their root causes.
```

### Tools vs Resources vs Prompts

| Feature | Purpose | Example |
|---|---|---|
| Tools | Perform actions | Restart an EC2 instance |
| Resources | Provide information | Read application logs |
| Prompts | Provide reusable templates | Analyse application logs |

**Easy way to remember:**

- Tools = Do something.
- Resources = Read something.
- Prompts = Guide the AI on what to do.

---

## 6. How does MCP work? (End-to-End Workflow)

Consider the following scenario:

User asks:

"Check the status of my EC2 instances."

The workflow:

1. User sends a request to the AI application.
2. The LLM determines that AWS information is required.
3. The MCP Host coordinates with the appropriate MCP Client.
4. The MCP Client communicates with the AWS MCP Server.
5. The MCP Server exposes an EC2-related tool.
6. The MCP Server executes the requested operation using AWS APIs.
7. AWS returns the EC2 instance information.
8. The MCP Server sends the result back to the MCP Client.
9. The LLM interprets the result.
10. The AI application provides a human-readable response.

Example response:

```text
EC2 Instance Status:

Instance ID: i-123456
Instance Type: t3.micro
State: Running
Region: us-east-1
```

**Important:** The LLM does not automatically get access to AWS. The MCP server must have the necessary AWS permissions and credentials.

---

## 7. MCP Communication and Transport

MCP uses JSON-RPC 2.0 as its message format.

JSON-RPC allows clients and servers to exchange structured requests, responses, and notifications.

MCP supports two standard transport mechanisms:

### 7.1 STDIO Transport

STDIO stands for Standard Input and Standard Output.

In this approach:
- The MCP Host starts the MCP Server as a local subprocess.
- The client sends messages through standard input.
- The server sends responses through standard output.

Example:

```text
AI Application
      |
      | stdin / stdout
      |
MCP Server Process
      |
Local Files / APIs
```

Common use cases:
- Local development.
- Filesystem MCP servers.
- Local database integrations.
- Developer tools.

### 7.2 Streamable HTTP Transport

Streamable HTTP is used when an MCP server is accessed over HTTP.

Example:

```text
AI Application
      |
      | HTTP
      |
MCP Server
      |
      v
Remote APIs / Database
```

Common use cases:
- Remote MCP servers.
- Cloud-hosted applications.
- Centralized enterprise integrations.
- Services accessed by multiple clients.

Streamable HTTP supports standard HTTP communication and optional streaming of server messages.

**Note:** The older HTTP+SSE transport is deprecated in favour of Streamable HTTP.

---

## 8. MCP Lifecycle

MCP follows a lifecycle to establish communication between the client and server.

### Step 1: Initialization

The client connects to the server and exchanges protocol information.

Both sides negotiate the supported protocol version and capabilities.

### Step 2: Capability Negotiation

The client and server communicate which features they support.

For example:

```text
MCP Server capabilities:
- Tools
- Resources
- Prompts

MCP Client capabilities:
- Sampling
- Roots
- Elicitation
```

These are examples of capabilities, not mandatory features.

### Step 3: Normal Operation

After initialization, the client can:
- Discover available tools.
- Call tools.
- Read resources.
- Retrieve prompts.

### Step 4: Shutdown

The connection is closed when the communication is no longer required.

---

## 9. Other Important MCP Concepts

Apart from Tools, Resources and Prompts, there are additional MCP concepts worth understanding.

### 9.1 Sampling

Sampling allows an MCP server to request the MCP client to perform an LLM interaction.

For example:

An MCP server retrieves application logs and asks the client to use its LLM to summarize the errors.

The server does not need to directly manage its own LLM connection.

### 9.2 Roots

Roots allow an MCP client to communicate filesystem boundaries or working locations that an MCP server may use as context.

For example:

```text
Allowed project directory:

/projects/myapp
```

Roots are informational boundaries, not a complete security mechanism. The server must still enforce filesystem access restrictions.

### 9.3 Elicitation

Elicitation allows an MCP server to request additional information from the user through the client.

Example:

The user asks:

"Create an EC2 instance."

The server needs additional information:

```text
Which instance type do you want?

1. t3.micro
2. t3.small
3. t3.medium
```

The client can collect the user's response before continuing.

### 9.4 Notifications

Notifications allow clients and servers to communicate events without requiring a normal request-response exchange.

Example:
- A server notifies the client that its available tools have changed.

---

## 10. MCP vs Traditional API Integration

| Feature | Traditional API | MCP |
|---|---|---|
| Purpose | Application communication | AI application integration |
| Communication | HTTP, REST, etc. | JSON-RPC over supported transports |
| Tool discovery | Usually custom | Standardized capability discovery |
| AI integration | Requires additional integration | Designed for AI application workflows |
| Standardization | Depends on API design | Common protocol |
| Reusability | API-specific integration | MCP-compatible clients and servers |

**Important:** MCP does not replace REST APIs.

MCP servers can internally communicate with REST APIs, databases, cloud services and other systems.

MCP provides a standardized interface for AI applications to use those capabilities.

---

## 11. MCP vs Function Calling

These two concepts are related but different.

### Function Calling

Function calling allows an LLM to request the execution of a function exposed by an application.

Example:

```python
get_weather(city="Hyderabad")
```

The application executes the function and returns the result to the LLM.

### MCP

MCP standardizes how AI applications discover and communicate with external capabilities.

An MCP server can expose multiple tools that an MCP client can discover and invoke.

| Function Calling | MCP |
|---|---|
| LLM requests function execution | Standardized client-server protocol |
| Functions are usually application-defined | Tools can be exposed by MCP servers |
| Integration is often application-specific | Reusable across MCP-compatible clients |
| Does not define a complete external integration protocol | Defines communication and capability conventions |

**Remember:** Function calling is a mechanism for requesting actions. MCP is a protocol for connecting AI applications to external capabilities.

---

## 12. Practical Example: Building an MCP Server Using Python

Let's understand how to create a simple MCP server.

### Step 1: Install MCP Python SDK

```bash
pip install "mcp[cli]"
```

### Step 2: Create server.py

```python
from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("DevOps-Server")

# Create a tool
@mcp.tool()
def get_server_status(server_name: str) -> str:
    """
    Retrieve server status.
    """
    return f"Server {server_name} is running"

# Create another tool
@mcp.tool()
def restart_server(server_name: str) -> str:
    """
    Restart a server.
    """
    return f"Server {server_name} restart requested"

# Start MCP server
if __name__ == "__main__":
    mcp.run(transport="stdio")
```

### Step 3: Understand the code

| Code | Explanation |
|---|---|
| FastMCP | Provides a convenient way to create MCP servers |
| @mcp.tool() | Exposes a Python function as an MCP tool |
| get_server_status() | Retrieves server status |
| restart_server() | Exposes a restart operation |
| mcp.run() | Starts the MCP server |

### Step 4: Expected tools

The MCP server exposes two tools:

```text
DevOps-Server

Available Tools:

1. get_server_status
   Input: server_name

2. restart_server
   Input: server_name
```

An MCP-compatible client can discover these tools and request their execution.

**Note:** This is a learning example. The functions return simulated responses; they do not actually interact with infrastructure.

---

## 13. MCP in DevOps – Real-World Use Cases

MCP is particularly useful for building AI-powered DevOps assistants.

### AWS MCP Server

Possible operations:
- List EC2 instances.
- Retrieve S3 bucket information.
- Check CloudWatch metrics.
- Retrieve AWS resource information.

### Kubernetes MCP Server

Possible operations:
- List pods.
- Check deployment status.
- Retrieve pod logs.
- Inspect Kubernetes events.
- Scale deployments, subject to permissions.

### GitHub MCP Server

Possible operations:
- Search repositories.
- Read source code.
- Create issues.
- Review pull requests.
- Retrieve commit information.

### Terraform MCP Integration

Possible operations:
- Read Terraform configuration.
- Inspect infrastructure information.
- Assist with infrastructure troubleshooting.
- Support approved infrastructure workflows.

### Monitoring MCP Integration

Possible operations:
- Retrieve Prometheus metrics.
- Query Grafana information.
- Analyse application logs.
- Investigate alerts.

### Example: AI-Powered DevOps Assistant

```text
              USER
                |
                v
        AI DEVOPS ASSISTANT
                |
                v
            MCP HOST
                |
        -------------------
        |        |        |
        v        v        v
      AWS     K8s      GitHub
      MCP     MCP       MCP
      Server  Server    Server
        |        |        |
        v        v        v
      AWS     EKS       GitHub
```

User asks:

"Check why my application is not accessible."

The AI assistant can:
1. Check the Kubernetes deployment.
2. Retrieve pod status.
3. Read application logs.
4. Check service configuration.
5. Review relevant GitHub changes.
6. Summarize the potential root cause.

---

## 14. MCP Security Best Practices

Security is extremely important when connecting AI applications to infrastructure.

### Important security practices

1. **Authentication:** Authenticate clients and servers appropriately.

2. **Authorization:** Give MCP servers only the permissions they require.

3. **Least Privilege:** Avoid granting unrestricted AWS, Kubernetes or database access.

4. **Human Approval:** Require approval before performing destructive operations.

5. **Input Validation:** Validate arguments before executing tools.

6. **Credential Management:** Store credentials securely using appropriate secret-management solutions.

7. **Audit Logging:** Maintain logs of tool calls and important operations.

8. **Network Security:** Protect remote MCP servers using appropriate authentication, TLS and network controls.

9. **Tool Restrictions:** Expose only the tools that are required.

10. **Untrusted Content:** Treat tool outputs and external content as untrusted input. Do not blindly follow instructions found inside retrieved data.

### Example

Suppose the user asks:

"Delete all EC2 instances."

A secure MCP implementation should not blindly execute this operation.

It should:
- Validate the request.
- Check permissions.
- Identify the affected instances.
- Require appropriate confirmation.
- Execute only an authorized operation.
- Record the action in audit logs.

---

## 15. MCP Interview Questions and Answers

### Q1. What is MCP?

MCP stands for Model Context Protocol. It is an open standard that allows AI applications to communicate with external tools, databases and services using a standardized protocol.

### Q2. Why was MCP introduced?

To reduce the need for custom integrations between AI applications and external systems and provide a reusable, standardized integration mechanism.

### Q3. What are the three main components of MCP architecture?

1. MCP Host
2. MCP Client
3. MCP Server

### Q4. What is the responsibility of an MCP Host?

The Host is the AI application that manages MCP clients and coordinates interactions between the LLM, user and external capabilities.

### Q5. What is an MCP Client?

It is the component that establishes communication with an MCP server and handles requests and responses.

### Q6. What is an MCP Server?

It is a service that exposes tools, resources and prompts to MCP clients.

### Q7. What are the three main server capabilities?

- Tools
- Resources
- Prompts

### Q8. What is the difference between Tools and Resources?

Tools perform actions, whereas Resources provide information or contextual data.

### Q9. What is the purpose of Prompts?

Prompts provide reusable templates that help standardize AI interactions and workflows.

### Q10. Which communication format does MCP use?

MCP uses JSON-RPC 2.0 for structured communication.

### Q11. What are the two standard MCP transports?

- STDIO
- Streamable HTTP

### Q12. What is STDIO transport?

It allows a locally running MCP server to communicate with an MCP client through standard input and output.

### Q13. What is Streamable HTTP?

It allows MCP clients and remote MCP servers to communicate over HTTP, with support for streaming.

### Q14. Can one MCP Host connect to multiple MCP Servers?

Yes. An MCP Host can manage multiple MCP clients, with each client typically maintaining a connection to an MCP server.

### Q15. Does MCP replace REST APIs?

No. MCP can use REST APIs internally. It provides a standardized interface through which AI applications can access external capabilities.

### Q16. What is the difference between MCP and function calling?

Function calling allows an LLM to request execution of functions. MCP provides a standardized protocol for discovering and communicating with external capabilities.

### Q17. What is MCP Sampling?

Sampling allows an MCP server to request an LLM interaction through the MCP client.

### Q18. What is MCP Elicitation?

Elicitation allows an MCP server to request additional information from the user through the client.

### Q19. What are MCP Roots?

Roots communicate filesystem boundaries or working locations that provide context for an MCP server.

### Q20. How can MCP help in DevOps?

MCP can connect AI assistants to AWS, Kubernetes, GitHub, databases and monitoring systems, enabling AI-assisted infrastructure management and troubleshooting.

### Q21. Can MCP servers be written in Python?

Yes. The official MCP Python SDK provides functionality for implementing MCP clients and servers.

### Q22. Is MCP limited to a particular LLM?

No. MCP is designed to be model-independent. Any compatible AI application can implement the protocol.

### Q23. Does MCP automatically provide security?

No. Authentication, authorization, permission management, input validation and user approval must be implemented appropriately.

### Q24. What happens during MCP initialization?

The client and server exchange initialization information, negotiate the protocol version and communicate supported capabilities.

### Q25. Can an MCP server expose multiple tools?

Yes. An MCP server can expose multiple tools, resources and prompts.

---

## 16. Important MCP Terminology – Quick Revision

| Term | Meaning |
|---|---|
| MCP | Model Context Protocol |
| Host | AI application |
| Client | Connects to MCP server |
| Server | Exposes external capabilities |
| Tools | Actions/functions |
| Resources | Contextual information |
| Prompts | Reusable prompt templates |
| JSON-RPC | Message format |
| STDIO | Local process communication |
| Streamable HTTP | Remote HTTP communication |
| Sampling | Server requests LLM interaction through client |
| Roots | Filesystem boundaries/context |
| Elicitation | Requests additional user information |
| Notifications | Event-based messages |

---

## 17. Official MCP Learning Resources

- MCP Official Website: https://modelcontextprotocol.io/
- MCP Documentation: https://modelcontextprotocol.io/docs/getting-started/intro
- MCP Architecture: https://modelcontextprotocol.io/docs/learn/architecture
- MCP Specification: https://modelcontextprotocol.io/specification/
- MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk
- MCP Servers Repository: https://github.com/modelcontextprotocol/servers

---

## 18. Final Takeaways

Remember these important points:

1. MCP stands for Model Context Protocol.
2. MCP is an open standard for connecting AI applications with external systems.
3. MCP architecture consists of Host, Client and Server.
4. MCP servers expose Tools, Resources and Prompts.
5. Tools are used to perform actions.
6. Resources provide contextual information.
7. Prompts provide reusable templates.
8. MCP uses JSON-RPC 2.0.
9. STDIO and Streamable HTTP are the standard transports.
10. MCP does not replace REST APIs.
11. MCP is model-independent.
12. Security and permission management are essential when using MCP in production.

**One-line interview answer:**

"MCP is an open standard that enables AI applications to connect with external tools, data sources and services through a standardized client-server architecture, making integrations reusable, consistent and easier to manage."
