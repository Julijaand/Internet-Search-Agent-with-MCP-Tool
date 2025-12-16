import asyncio
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.mcp import MCPServerStdio

load_dotenv()

# Configure MCP server
server = MCPServerStdio(
    command="/Users/julijaand/.local/bin/uv",
    args=[
        "--directory",
        "/Users/julijaand/Desktop/NCL/My/Complete Generative AI Course RAG, AI Agents & Deployment/section_9_mcp/9_5_practice_internet_search_mcp/mcp_server",
        "run",
        "internet_search.py",
    ],
)


async def main():
    """
    PydanticAI agent that uses the internet_search MCP tool
    to answer user queries.
    """
    async with server:
        agent = Agent(
            model="groq:llama-3.3-70b-versatile",
            toolsets=[server],
            system_prompt=(
                "You are a helpful research assistant. "
                "When asked a question, use the internet_search tool to find relevant information. "
                "Summarize the findings in a clear, concise manner."
            ),
        )
        
        # User query
        user_query = "What are the latest developments in quantum computing?"
        
        print(f"\n🔍 Searching for: {user_query}\n")
        
        result = await agent.run(user_query)
        
        print("\n" + "="*80)
        print("📊 AGENT RESPONSE:")
        print("="*80)
        print(result.output)
        print("="*80 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
