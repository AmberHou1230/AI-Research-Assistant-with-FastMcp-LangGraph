# AI Research Assistant with FastMCP and LangGraph


A Streamlit research assistant that uses LangGraph to choose between search and local note tools. Tavily provides optional web search, while a custom FastMCP server stores text notes for follow-up questions.


## Aim


Use the Model Context Protocol (MCP) to connect multiple tool servers to one conversational research workflow. Make it possible to search for a topic, summarize sources, and revisit saved findings from the same interface.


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
| `app.py` | Streamlit UI and session history |
| `agent.py` | LangGraph orchestration and MCP sessions |
| `mcp_server.py` | Local tools to list, read, and create notes |


This portfolio demo adapts the supplied **Build an Intelligent AI Assistant with FastMCP and LangGraph** project.
