# AI Research Assistant with FastMCP and LangGraph

A Streamlit research assistant that uses LangGraph to choose between search and local note tools. Tavily provides optional web search, while a custom FastMCP server stores text notes for follow-up questions.

## Aim

Use the Model Context Protocol (MCP) to connect multiple tool servers to one conversational research workflow. Make it possible to search for a topic, summarize sources, and revisit saved findings from the same interface.

## Approach

1. Streamlit passes the current question and earlier chat turns to the LangGraph agent.
2. The agent loads tools from the local FastMCP server and, when configured, the Tavily MCP server.
3. The model selects tools during the conversation. When asked to save findings, it can create a new note in the local notes directory and retrieve it in a follow-up turn.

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
| `app.py` | Streamlit UI and session history |
| `agent.py` | LangGraph orchestration and MCP sessions |
| `mcp_server.py` | Local tools to list, read, and create notes |

This portfolio demo adapts the supplied **Build an Intelligent AI Assistant with FastMCP and LangGraph** project.
