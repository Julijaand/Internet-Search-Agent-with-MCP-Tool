import asyncio
import streamlit as st
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.mcp import MCPServerStdio
from crewai import Agent as CrewAgent, Task, Crew
from crewai_tools import MCPServerAdapter
from mcp import StdioServerParameters

load_dotenv()

# Page config
st.set_page_config(
    page_title="AI Search Agent",
    page_icon="🔍",
    layout="wide"
)

# Configure MCP server
@st.cache_resource
def get_mcp_server():
    return MCPServerStdio(
        command="/Users/julijaand/.local/bin/uv",
        args=[
            "--directory",
            "/Users/julijaand/Desktop/NCL/My/Complete Generative AI Course RAG, AI Agents & Deployment/section_9_mcp/9_5_practice_internet_search_mcp/mcp_server",
            "run",
            "internet_search.py",
        ],
    )


async def search_with_pydantic_agent(query: str):
    """Run the PydanticAI agent search (fast, single agent)"""
    server = get_mcp_server()
    
    async with server:
        agent = Agent(
            model="groq:llama-3.1-8b-instant",
            toolsets=[server],
            system_prompt=(
                "You are a helpful research assistant. "
                "When the user asks a question, you MUST use the internet_search tool to find relevant information. "
                "After receiving search results, analyze them and provide a comprehensive summary. "
                "Format your response with clear structure and bullet points when appropriate."
            ),
        )
        
        result = await agent.run(query)
        return result.output


def search_with_crewai_agents(query: str):
    """Run the CrewAI multi-agent search (detailed, two-agent analysis)"""
    # MCP server parameters
    server_params = StdioServerParameters(
        command="/Users/julijaand/.local/bin/uv",
        args=[
            "--directory",
            "/Users/julijaand/Desktop/NCL/My/Complete Generative AI Course RAG, AI Agents & Deployment/section_9_mcp/9_5_practice_internet_search_mcp/mcp_server",
            "run",
            "internet_search.py",
        ],
    )
    
    # Use MCPServerAdapter context manager
    with MCPServerAdapter(server_params) as mcp_tools:
        # Research Agent (using llama-3.3-70b with higher rate limits)
        research_agent = CrewAgent(
            role="Internet Research Specialist",
            goal="Search the internet for accurate and up-to-date information on: {topic}",
            backstory="You are an expert at finding and gathering relevant information from the internet using search tools.",
            tools=mcp_tools,
            llm="groq/llama-3.3-70b-versatile",
            verbose=False,
        )
        
        # Summary Agent (using llama-3.3-70b with higher rate limits)
        summary_agent = CrewAgent(
            role="Information Analyst",
            goal="Analyze research findings and create clear, comprehensive summaries about: {topic}",
            backstory="You excel at synthesizing information from multiple sources into well-structured, easy-to-understand summaries.",
            llm="groq/llama-3.3-70b-versatile",
            verbose=False,
        )
        
        # Tasks
        research_task = Task(
            description=f"Search for information about: {query}. Use the internet_search tool to find relevant and recent information.",
            expected_output="Detailed findings from internet search with key points and sources.",
            agent=research_agent,
        )
        
        summary_task = Task(
            description=f"Analyze the research findings about '{query}' and create a comprehensive summary with key insights, trends, and important details.",
            expected_output="A well-structured summary with bullet points, key findings, and clear insights.",
            agent=summary_agent,
        )
        
        # Crew
        crew = Crew(
            agents=[research_agent, summary_agent],
            tasks=[research_task, summary_task],
            verbose=False,
        )
        
        # Execute
        result = crew.kickoff(inputs={"topic": query})
        return result.raw


def main():
    # Header
    st.title("🔍 AI-Powered Internet Search Agent")
    st.markdown("Ask me anything and I'll search the internet for the latest information!")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Agent Mode")
        agent_mode = st.radio(
            "Choose your agent:",
            ["PydanticAI (Fast)", "CrewAI (Detailed)"],
            help="PydanticAI: Single agent, faster results\nCrewAI: Multi-agent, more detailed analysis"
        )
        
        st.markdown("---")
        
        st.header("About")
        if "PydanticAI" in agent_mode:
            st.info(
                "**PydanticAI Mode** 🚀\n\n"
                "- Single agent\n"
                "- Faster results (~5-10s)\n"
                "- Quick summaries\n"
                "- MCP tool integration\n"
                "- Groq LLM (Llama 3.1 8B)"
            )
        else:
            st.info(
                "**CrewAI Mode** 🎯\n\n"
                "- Multi-agent system\n"
                "- Research + Analysis agents\n"
                "- More detailed summaries (~15-30s)\n"
                "- MCP tool integration\n"
                "- Groq LLM (Llama 3.1 8B)"
            )
        
        st.markdown("---")
        
        st.header("Example Queries")
        examples = [
            "What are the latest developments in AI?",
            "Best practices for Python async programming",
            "Current trends in renewable energy",
            "How does quantum computing work?",
            "Latest smartphone releases 2024"
        ]
        
        for example in examples:
            if st.button(example, use_container_width=True):
                st.session_state.query = example
    
    # Main content
    col1, col2 = st.columns([3, 1])
    
    with col1:
        query = st.text_input(
            "Enter your question:",
            value=st.session_state.get("query", ""),
            placeholder="e.g., What are the latest AI developments?",
            key="query_input"
        )
    
    with col2:
        st.write("")  # Spacing
        st.write("")  # Spacing
        search_button = st.button("🔍 Search", type="primary", use_container_width=True)
    
    # Search execution
    if search_button and query:
        if "PydanticAI" in agent_mode:
            spinner_text = "🤔 Searching with PydanticAI agent..."
        else:
            spinner_text = "🤔 Searching with CrewAI agents (Research + Analysis)..."
        
        with st.spinner(spinner_text):
            try:
                # Run selected agent
                if "PydanticAI" in agent_mode:
                    result = asyncio.run(search_with_pydantic_agent(query))
                else:
                    result = search_with_crewai_agents(query)
                
                # Display results
                st.success(f"✅ Search completed with {agent_mode}!")
                
                st.markdown("### 📊 Results:")
                st.markdown("---")
                st.markdown(result)
                
                # Store in session state
                if "search_history" not in st.session_state:
                    st.session_state.search_history = []
                
                st.session_state.search_history.append({
                    "query": query,
                    "result": result,
                    "mode": agent_mode
                })
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.exception(e)
    
    elif search_button and not query:
        st.warning("⚠️ Please enter a question first!")
    
    # Search history
    if "search_history" in st.session_state and st.session_state.search_history:
        st.markdown("---")
        st.markdown("### 📜 Recent Searches")
        
        for idx, item in enumerate(reversed(st.session_state.search_history[-5:])):
            mode_badge = "🚀" if "PydanticAI" in item.get("mode", "") else "🎯"
            with st.expander(f"{mode_badge} {item['query']}", expanded=False):
                st.caption(f"Mode: {item.get('mode', 'Unknown')}")
                st.markdown(item['result'])
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: gray;'>"
        "Built with PydanticAI + CrewAI + MCP + Streamlit | "
        "Powered by Groq & DuckDuckGo"
        "</div>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
