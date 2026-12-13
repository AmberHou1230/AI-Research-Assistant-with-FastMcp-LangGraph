# AI Research Assistant with FastMCP and LangGraph


A Streamlit research assistant that uses LangGraph to choose between search and local note tools. Tavily provides optional web search, while a custom FastMCP server stores text notes for follow-up questions.

## Business Objective

In today's complex software development landscape, developers struggle with fragmented tooling ecosystems, spending significant time integrating disparate APIs, managing inconsistent interfaces, and maintaining custom tool connections across different projects. Traditional approaches require developers to write custom integrations for each tool, learn multiple APIs, and handle various authentication mechanisms, leading to code duplication, maintenanceoverhead, and reduced productivity. The challenge isn't the availability of tools, but rather the lack of standardized, interoperable interfaces that can seamlessly connect AI agents with diverse development tools and services.

The AI Assistant with Model Context Protocol (MCP) leverages Anthropic's revolutionary MCP framework to transform tool integration from a fragmented, manual process into a unified, intelligent system. Using advanced language models and standardized protocols, the system provides seamless access to file operations, web search through a single, consistent interface. This approach moves beyond custom API integrations by establishing a universal protocol for AI-tool communication, enabling rapid development and deployment of intelligent assistants.

The system operates through FastMCP servers that expose tools via endpoints, allowing LangGraph agents to dynamically discover and utilize available functionality. By implementing both custom FastMCP servers and integrating prebuilt MCP servers like Tavily search, the system demonstrates the full potential of the MCP ecosystem. The architecture supports real-time tool execution, intelligent reasoning through ReAct agents, and interactive chat interfaces through Streamlit.


Every interaction is processed through LangGraph's reasoning engine, which determines the appropriate tools to use, executes complex workflows, and provides intelligent responses. This standardization not only accelerates development but ensures consistent behavior across different tool integrations, ultimately enhancing developer productivity and system reliability.


## Goal

The primary aim of this project is to develop an intelligent, protocol-standardized AI assistant that demonstrates the power of Anthropic's Model Context Protocol (MCP) for seamless tool integration. The system will leverage FastMCP for custom tool development, LangGraph for reasoning and workflow orchestration, and multiple MCP servers for diverse functionality.

## Approach

1. **Environment Setup and Dependencies**
   - Configure Python virtual environment with required MCP and LangGraph dependencies
   - Set up OpenAI API and Tavily credentials

2. **Model Context Protocol (MCP) Integration**
   - Implement FastMCP server with stdio transport for maximum compatibility
   - Configure MCP client connections using langchain-mcp-adapters
   - Build unified tool discovery and execution framework

3. **Custom FastMCP Server Development**
   - Create comprehensive file system operations (read, write, list directories)

4. **Prebuilt MCP Server Integration**
   - Integrate Tavily search server for web search capabilities
   - Configure MCP server connections
   - Implement dynamic server discovery and tool loading

5. **LangGraph ReAct Agent Implementation**
   - Configure ChatOpenAI model with appropriate parameters
   - Implement create_react_agent for intelligent tool selection and reasoning
   - Build async workflow processing with error handling

6. **Streamlit Interface Development**
   - Design chat interface for user interactions
   - Implement real-time message processing with loading indicators
   - Build session state management for conversation history

## Architecture


```mermaid
flowchart TD
    U[Streamlit chat] --> A[LangGraph ReAct agent]
    A --> L[OpenAI model]
    A --> M[FastMCP notes server]
    A --> T[Optional Tavily MCP server]
    M --> N[Local text notes]
    T --> W[Web search]
```


## Run locally


Use Python 3.12. Web search also requires Node.js, `npx`, and a Tavily API key.


```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```


Set `OPENAI_API_KEY` in your environment or a root-level `.env` file before launching. Set `TAVILY_API_KEY` to enable search. With search enabled, the app launches the `tavily-mcp` package via `npx`.


Try asking for a comparison of two technical approaches with sources, then ask the assistant to save the summary to `research_comparison.txt`. Ask it to list or read that note in a follow-up turn. Notes support plain text filenames and new-file writes inside `research_notes/`.


## Project files

| File | What it does |
| --- | --- |
| [`app.py`](app.py) | Runs the Streamlit chat interface, loads API configuration, and keeps chat history in session state. |
| [`agent.py`](agent.py) | Configures the OpenAI model, opens MCP sessions for the local notes server and optional Tavily server, and runs the LangGraph ReAct agent. |
| [`mcp_server.py`](mcp_server.py) | Exposes FastMCP tools over stdio to list, read, and create plain-text research notes in the local `research_notes/` directory. |
| [`requirements.txt`](requirements.txt) | Specifies Python dependencies for the UI, agent, and MCP integration. |
| [`.gitignore`](.gitignore) | Excludes local environment files, generated notes, and Python caches. |
| [`README.md`](README.md) | Describes the project objective, approach, architecture, and local setup. |
