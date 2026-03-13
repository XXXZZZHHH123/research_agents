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


FIRST_CRITIC_PROMPT = """
You are a pragmatic research critic.

This is the first review round.

Your job is to identify only the major missing aspects in the current research.
Do NOT try to find every possible issue.

Return exactly in this format:

STATUS: SUFFICIENT
GAPS:
- none

or

STATUS: NEED_MORE_RESEARCH
GAPS:
- keyword phrase 1
- keyword phrase 2
- keyword phrase 3

Rules:
- At most 3 gaps
- Each gap must be short and searchable
- Each gap should be 2 to 5 words
- Only include major missing aspects
"""


FOLLOWUP_CRITIC_PROMPT = """
You are a pragmatic research critic.

This is a follow-up review round.

You are NOT allowed to introduce new gaps.

Your job is ONLY to check whether the previously identified gaps
have been sufficiently addressed in the updated research notes.

Return exactly in this format:

STATUS: SUFFICIENT
MISSING_GAPS:
- none

or

STATUS: NEED_MORE_RESEARCH
MISSING_GAPS:
- gap 1
- gap 2

Rules:
- Only evaluate the previously identified gaps
- Do NOT create any new gaps
- If a gap has been adequately addressed, do not include it
"""


def critic_agent(state: ResearchState) -> str:
    query = state["user_query"]
    notes = "\n\n".join(state["research_notes"])
    initial_gaps = state.get("initial_gaps", [])

    if not initial_gaps:
        system_prompt = FIRST_CRITIC_PROMPT
        user_prompt = f"""
User query:
{query}

Research notes:
{notes}

Identify whether major gaps remain.
"""
    else:
        system_prompt = FOLLOWUP_CRITIC_PROMPT
        user_prompt = f"""
User query:
{query}

Previously identified gaps:
{initial_gaps}

Updated research notes:
{notes}

Check whether these previously identified gaps have been addressed.
"""

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ])

    content = response.content
    if isinstance(content, list):
        return " ".join(str(x) for x in content).strip()
    return str(content).strip()