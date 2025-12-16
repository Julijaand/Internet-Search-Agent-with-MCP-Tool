# Internet Search Agent with MCP Tool - Practice Exercise

Complete implementation of an Internet Search Agent using Model Context Protocol (MCP) with both PydanticAI and CrewAI frameworks.

## Project Overview

This project demonstrates how to:
- Create a custom MCP tool for internet searching
- Integrate MCP tools with PydanticAI agents
- Build multi-agent systems with CrewAI using MCP tools
- Use DuckDuckGo for web searches without requiring API keys

## Project Structure

```
9_5_practice_internet_search_mcp/
├── mcp_server/
│   └── internet_search.py      # MCP server with internet_search tool
├── pydantic_agent.py            # Single PydanticAI agent
├── crewai_agents.py             # Multi-agent CrewAI system
├── .env                         # Environment variables
├── .env.template                # Template for environment setup
└── README.md                    # This file
```

## Features

### MCP Server (`mcp_server/internet_search.py`)
- **Tool**: `internet_search(query: str)` 
- Uses DuckDuckGo HTML search (no API key needed)
- Returns top 5 search results with titles, snippets, and URLs
- Handles errors gracefully with timeout and exception handling

### PydanticAI Agent (`pydantic_agent.py`)
- Single agent that uses the internet_search MCP tool
- Searches for information based on user queries
- Summarizes findings in a clear, concise manner
- Example query: "What are the latest developments in quantum computing?"

### CrewAI Multi-Agent System (`crewai_agents.py`)
- **Research Agent**: Uses internet_search tool to gather information
- **Summary Agent**: Analyzes and summarizes the research findings
- Sequential workflow: Research → Analysis → Summary
- Example topic: "Artificial Intelligence in healthcare 2024"

## Setup Instructions

### 1. Install UV (if not already installed)

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Navigate to Project Directory

```bash
cd "/Users/julijaand/Desktop/NCL/My/Complete Generative AI Course RAG, AI Agents & Deployment/section_9_mcp/9_5_practice_internet_search_mcp"
```

### 3. Initialize UV Project

```bash
uv init
uv venv
source .venv/bin/activate  # On macOS/Linux
# .venv\Scripts\activate   # On Windows
```

### 4. Install Dependencies

**For MCP Server:**
```bash
cd mcp_server
uv add "mcp[cli]" requests beautifulsoup4 python-dotenv
cd ..
```

**For PydanticAI:**
```bash
uv add "pydantic-ai-slim[mcp]" "pydantic-ai-slim[groq]" python-dotenv
```

**For CrewAI:**
```bash
uv add crewai crewai-tools litellm python-dotenv
```

### 5. Configure Environment Variables

```bash
cp .env.template .env
```

Edit `.env` and add your Groq API key:
```
GROQ_API_KEY=your_actual_groq_api_key_here
```

Get your free Groq API key at: https://console.groq.com

## Usage

### Test MCP Server Independently

```bash
cd mcp_server
uv run internet_search.py
# The server will start and wait for MCP protocol messages
```

### Run PydanticAI Agent

```bash
python pydantic_agent.py
```

**Output:**
- Searches for "latest developments in quantum computing"
- Returns summarized findings from top search results

### Run CrewAI Multi-Agent System

```bash
python crewai_agents.py
```

**Workflow:**
1. Research Agent searches for "AI in healthcare 2024"
2. Gathers top search results with details
3. Summary Agent analyzes the findings
4. Produces structured summary with key points

## How It Works

### MCP Architecture

```
┌─────────────────┐
│  AI Agent       │ (PydanticAI or CrewAI)
│  (Client)       │
└────────┬────────┘
         │
         │ MCP Protocol
         │
┌────────▼────────┐
│  MCP Server     │
│  (internet_     │
│   search.py)    │
└────────┬────────┘
         │
         │ HTTP Requests
         │
┌────────▼────────┐
│  DuckDuckGo     │
│  Search API     │
└─────────────────┘
```

### Key Concepts

1. **MCP Tool Registration**: The `@mcp.tool()` decorator exposes functions as MCP tools
2. **MCPServerStdio**: Runs the MCP server via standard input/output
3. **Toolsets**: AI agents receive tools from MCP servers automatically
4. **Agent Decision**: LLMs decide when to call tools based on user queries

## Customization

### Change Search Query (PydanticAI)

Edit `pydantic_agent.py`:
```python
user_query = "Your custom search query here"
```

### Change Research Topic (CrewAI)

Edit `crewai_agents.py`:
```python
topic = "Your custom research topic here"
```

### Add More Search Sources

Modify `mcp_server/internet_search.py` to add:
- Google Custom Search API
- Bing Search API
- SerpAPI
- Custom web scraping logic

### Extend CrewAI System

Add more agents:
- **Fact Checker Agent**: Verifies information accuracy
- **Citation Agent**: Formats proper citations
- **Report Writer Agent**: Creates detailed reports

## Troubleshooting

### Import Errors

Make sure you're using the correct virtual environment:
```bash
which python  # Should point to .venv/bin/python
```

### MCP Server Not Responding

Check the path in `MCPServerStdio` configuration:
- Verify `command` points to your UV installation
- Verify `--directory` path is absolute and correct

### Rate Limiting

DuckDuckGo may rate limit requests. If this happens:
- Add delays between requests
- Use alternative search APIs
- Implement caching for repeated queries

### LiteLLM Warnings

FastAPI warnings from litellm are harmless and don't affect functionality.

## Learning Outcomes

After completing this exercise, you will understand:

✅ How to create custom MCP tools for any functionality  
✅ How MCP servers communicate with AI agents  
✅ How to integrate MCP tools with PydanticAI  
✅ How to build multi-agent systems with CrewAI using MCP  
✅ The benefits of standardized tool protocols  

## Next Steps

1. **Add Caching**: Store search results to avoid redundant API calls
2. **Implement Rate Limiting**: Add intelligent request throttling
3. **Multi-Source Search**: Combine results from multiple search engines
4. **Advanced Parsing**: Extract structured data (prices, dates, entities)
5. **Conversational Interface**: Build a chat interface for the agents

## Resources

- [MCP Documentation](https://modelcontextprotocol.io/)
- [PydanticAI Docs](https://ai.pydantic.dev/)
- [CrewAI Documentation](https://docs.crewai.com/)
- [DuckDuckGo Search](https://duckduckgo.com/)

## License

This project is for educational purposes as part of the Complete Generative AI Course.
