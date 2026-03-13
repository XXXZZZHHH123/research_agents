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
    temperature=0
)


def coordinator_agent(state: ResearchState) -> str:
    """
    Use an LLM to decide which agent should act next.
    Must return exactly one of:
    - research
    - critic
    - summarize
    """

    system_prompt = """
You are the coordinator of a multi-agent research assistant team.

Your job is to decide which agent should act next.

Available agents:
- research
- critic
- summarize

Decision rules:
1. If there are no research notes yet, choose research.
2. If there are research notes but no critique feedback yet, choose critic.
3. If critique feedback contains 'STATUS: NEED_MORE_RESEARCH', choose research.
4. If critique feedback contains 'STATUS: SUFFICIENT', choose summarize.

Return ONLY one word:
research
or
critic
or
summarize
""".strip()

    user_prompt = f"""
User query:
{state["user_query"]}

Research notes:
{state["research_notes"]}

Critique feedback:
{state["critique_feedback"]}

Research round:
{state["research_round"]}

Max rounds:
{state["max_rounds"]}

Which agent should act next?
""".strip()

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ])

    if isinstance(response.content, list):
        decision = " ".join(str(item) for item in response.content).strip().lower()
    else:
        decision = str(response.content).strip().lower()

    return decision