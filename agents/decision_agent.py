from crewai import Agent, Task, Crew, LLM
from tools.rag_tool import add_document, search_docs
from tools.apify_tool import fetch_event_data
from agents.polymarket_agent import get_polymarket_traders
from agents.kalshi_agent import get_kalshi_traders
import os
# from crewai import LLM

llm = LLM(
    model="llama3.1-8b",  # safer model
    base_url="https://api.cerebras.ai/v1",
    api_key=os.getenv("CEREBRAS_API_KEY")
)

def run_decision_flow(query):

    # Step 1: Get traders
    traders = get_polymarket_traders() + get_kalshi_traders()

    # Step 2: Store in RAG
    for t in traders:
        add_document(str(t))

    # Step 3: Enrich using APIFY
    enrichment = fetch_event_data(query)

    # Step 4: Retrieve relevant traders
    relevant = search_docs(query)

    # Step 5: CrewAI agents
    analyst = Agent(
        role="Market Analyst",
        goal="Analyze traders and recommend best ones",
        backstory="Expert in prediction markets",
        llm=llm
    )

    task = Task(
        description=f"""
    You are a professional prediction market analyst.

    User Query:
    {query}

    Available Trader Data:
    {relevant}

    External Market Context:
    {enrichment}

    Instructions:
    1. Identify traders with consistent performance (not just high volume)
    2. Match traders to the query niche (NBA, Politics, Weather, etc.)
    3. Explain WHY each trader is good
    4. Mention risks if any
    5. Give final recommendation clearly

    Output format:
    - Top Trader
    - Reason
    - Risk Level (Low/Medium/High)
    - Alternative Traders
    """,
        expected_output="""
    A structured recommendation including:
    - Best trader to follow
    - Justification
    - Risk level
    - Alternative options
    """,
        agent=analyst
    )
    crew = Crew(
        agents=[analyst],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()

    return {
        "query": query,
        "recommendation": result,
        "traders": relevant
    }