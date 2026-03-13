from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from state import ResearchState
from tools.search_tool import search_web
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model=os.getenv("MODEL_ID"),
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
    temperature=0.3
)

SYSTEM_PROMPT = """
You are a research assistant.

Your job is to gather useful information about a topic.

Use the provided search results to create concise research notes.

Rules:
- Focus on factual information
- Use bullet points
- Do not summarize yet
- If there are remaining gaps, focus specifically on those gaps
"""

def research_agent(state: ResearchState) -> str:
    user_query = state["user_query"]
    remaining_gaps = state.get("remaining_gaps", [])

    search_queries = build_gap_queries(user_query, remaining_gaps)

    all_search_results = []

    print(f"[Research] remaining gaps for this round: {remaining_gaps}")

    for i, query in enumerate(search_queries, start=1):
        print(f"[Research] searching ({i}/{len(search_queries)}): {query}")
        result = search_web(query)
        all_search_results.append(f"Search Query: {query}\n{result}")

    combined_search_results = "\n\n" + ("\n\n".join(all_search_results))

    user_prompt = f"""
User query:
{user_query}

Remaining gaps to address:
{remaining_gaps if remaining_gaps else "None"}

Search results:
{combined_search_results}

Write research notes about the topic.
"""

    response = llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_prompt)
    ])

    content = response.content
    if isinstance(content, list):
        notes = " ".join(str(x) for x in content)
    else:
        notes = str(content)

    return notes.strip()

def build_gap_queries(user_query: str, gaps: list[str]) -> list[str]:
    queries = []

    if not gaps:
        queries.append(user_query)
        return queries

    for gap in gaps:
        q = f"{user_query} {gap}".strip()
        queries.append(q[:300])

    return queries