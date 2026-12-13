# AI Research Assistant with FastMCP and LangGraph


A Streamlit research assistant that uses LangGraph to choose between search and local note tools. Tavily provides optional web search, while a custom FastMCP server stores text notes for follow-up questions.

## Business Problem

In today's complex software development landscape, developers struggle with fragmented tooling ecosystems, spending significant time integrating disparate APIs, managing inconsistent interfaces, and maintaining custom tool connections across different projects. Traditional approaches require developers to write custom integrations for each tool, learn multiple APIs, and handle various authentication mechanisms, leading to code duplication, maintenanceoverhead, and reduced productivity. The challenge isn't the availability of tools, but rather the lack of standardized, interoperable interfaces that can seamlessly connect AI agents with diverse development tools and services.

The AI Assistant with Model Context Protocol (MCP) leverages Anthropic's revolutionary MCP framework to transform tool integration from a fragmented, manual process into a unified, intelligent system. Using advanced language models and standardized protocols, the system provides seamless access to file operations, web search through a single, consistent interface. This approach moves beyond custom API integrations by establishing a universal protocol for AI-tool communication, enabling rapid development and deployment of intelligent assistants.

The system operates through FastMCP servers that expose tools via endpoints, allowing LangGraph agents to dynamically discover and utilize available functionality. By implementing both custom FastMCP servers and integrating prebuilt MCP servers like Tavily search, the system demonstrates the full potential of the MCP ecosystem. The architecture supports real-time tool execution, intelligent reasoning through ReAct agents, and interactive chat interfaces through Streamlit.


Every interaction is processed through LangGraph's reasoning engine, which determines the appropriate tools to use, executes complex workflows, and provides intelligent responses. This standardization not only accelerates development but ensures consistent behavior across different tool integrations, ultimately enhancing developer productivity and system reliability.


## Goal


Use the Model Context Protocol (MCP) to connect multiple tool servers to one conversational research workflow. Make it possible to search for a topic, summarize sources, and revisit saved findings from the same interface. The system will leverage FastMCP for custom tool development, LangGraph for reasoning and
workflow orchestration, and multiple MCP servers for diverse functionality.



## Approach

1. **Set up the environment and dependencies**
   - Create a Python virtual environment and install the dependencies for Streamlit, LangGraph, and MCP.
   - Configure the OpenAI API key. Add a Tavily API key and Node.js if you want web search.

2. **Connect to MCP servers**
   - Launch the local FastMCP server over standard input and output (stdio).
   - Open an MCP client session and discover the tools the server exposes. Load them into LangGraph with the MCP adapters.

3. **Implement the custom FastMCP server**
   - Expose tools to list, read, and create research notes in the dedicated local notes directory.
   - Accept plain text filenames and create new files without overwriting existing notes.

4. **Integrate a prebuilt search server**
   - Launch the optional Tavily MCP server when a Tavily API key is configured.
   - Discover its search tools and combine them with the local note tools for that request.

5. **Orchestrate tool use with LangGraph**
   - Configure the OpenAI chat model and build a LangGraph ReAct agent with the tools discovered in that request.
   - Pass the current question and earlier chat turns to the agent. Keep MCP sessions open while the agent uses the tools, and surface errors when a request fails.
   - Let the agent search when requested, summarize what it finds, and save notes when the user asks.

6. **Build the Streamlit chat interface**
   - Display the conversation and show a loading indicator while the agent runs.
   - Keep chat history in Streamlit session state so follow-up questions can reuse earlier context.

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


| File | Role |
| --- | --- |
| `app.py` | Streamlit web application providing intuitive chat interface for interacting with the AI assistant. Handles async operations, session management, API key configuration, and real-time message processing with loading states. |
| `agent.py` | Core AI agent implementation using LangGraph's ReAct framework with MultiServerMCPClient for connecting to both custom FastMCP servers and prebuilt MCP servers. Handles tool discovery, execution, and response generation with comprehensive error handling. |
| `mcp_server.py` | Custom FastMCP server providing file operations, system monitoring, database management, and safe shell execution. Implements proper MCP protocol with HTTP transport and structured tool definitions using @mcp.tool() decorators. |
