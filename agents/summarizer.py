from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from state import ResearchState
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model=os.getenv("MODEL_ID"),
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
    temperature=0.2
)

SYSTEM_PROMPT = """
You are a research summarizer.

Your job is to produce a clear and balanced final answer based on research notes.

Structure your answer as:

Topic
Key Findings
Pros
Cons
Conclusion

Be concise and factual.
"""


def summarizer_agent(state: ResearchState) -> str:

    query = state["user_query"]
    notes = "\n\n".join(state["research_notes"])
    critique = state["critique_feedback"]

    user_prompt = f"""
User query:
{query}

Research notes:
{notes}

Critic feedback:
{critique}

Produce the final research summary.
"""

    response = llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_prompt)
    ])

    if isinstance(response.content, list):
        summary = " ".join(str(item) for item in response.content)
    else:
        summary = str(response.content)

    return summary.strip()