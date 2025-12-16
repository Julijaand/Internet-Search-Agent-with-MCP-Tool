from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM
from crewai_tools import MCPServerAdapter
from mcp import StdioServerParameters

load_dotenv()

# Configure LLM
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.3,
)

# Configure MCP server
server_params = StdioServerParameters(
    command="/Users/julijaand/.local/bin/uv",
    args=[
        "--directory",
        "/Users/julijaand/Desktop/NCL/My/Complete Generative AI Course RAG, AI Agents & Deployment/section_9_mcp/9_5_practice_internet_search_mcp/mcp_server",
        "run",
        "internet_search.py",
    ],
)

def search_and_summarize(topic):
    """
    CrewAI multi-agent system that uses internet_search MCP tool.
    Research Agent searches, Summary Agent analyzes.
    """
    with MCPServerAdapter(server_params) as mcp_tools:
        print(f"Available tools from MCP Server: {[tool.name for tool in mcp_tools]}\n")

        # Agent 1: Research Agent
        research_agent = Agent(
            role="Internet Research Specialist",
            goal="Search the internet for relevant and up-to-date information on given topics",
            backstory=(
                "You are an expert at finding information online. "
                "You use search tools to gather comprehensive data from various sources."
            ),
            tools=mcp_tools,
            llm=llm,
            verbose=True,
        )

        # Agent 2: Summary Agent
        summary_agent = Agent(
            role="Information Analyst",
            goal="Analyze and summarize research findings into clear, actionable insights",
            backstory=(
                "You are a skilled analyst who excels at processing large amounts of information "
                "and distilling it into concise, valuable summaries. You identify key points, "
                "trends, and relevant details."
            ),
            llm=llm,
            verbose=True,
        )

        # Task 1: Research Task
        research_task = Task(
            description=(
                "Use the internet_search tool to find information about: {topic}. "
                "Gather comprehensive details including recent developments, key facts, "
                "and relevant sources."
            ),
            expected_output=(
                "A detailed collection of search results with titles, descriptions, "
                "and URLs from the internet search."
            ),
            agent=research_agent,
        )

        # Task 2: Summary Task
        summary_task = Task(
            description=(
                "Analyze the research findings from the previous task about {topic}. "
                "Create a well-structured summary that highlights:\n"
                "1. Key findings and main points\n"
                "2. Recent developments or trends\n"
                "3. Important facts or statistics\n"
                "4. Relevant sources for further reading"
            ),
            expected_output=(
                "A clear, organized summary in 3-5 paragraphs that captures the essence "
                "of the research findings with proper citations."
            ),
            agent=summary_agent,
        )

        # Create Crew
        crew = Crew(
            agents=[research_agent, summary_agent],
            tasks=[research_task, summary_task],
            verbose=True,
        )
        
        print("\n" + "="*80)
        print(f"🔬 RESEARCHING TOPIC: {topic}")
        print("="*80 + "\n")
        
        result = crew.kickoff(inputs={"topic": topic})
        
        print("\n" + "="*80)
        print("📊 FINAL SUMMARY:")
        print("="*80)
        print(result.raw)
        print("="*80 + "\n")


def main():
    # User topic
    topic = "Artificial Intelligence in healthcare 2024"
    search_and_summarize(topic)


if __name__ == "__main__":
    main()
