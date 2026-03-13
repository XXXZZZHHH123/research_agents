from typing import TypedDict, List


class ResearchState(TypedDict):
    user_query: str
    research_notes: List[str]
    critique_feedback: str
    initial_gaps: List[str]
    remaining_gaps: List[str]
    final_summary: str
    next_agent: str
    research_round: int
    max_rounds: int


def create_initial_state(user_query: str, max_rounds: int = 2) -> ResearchState:
    return ResearchState(
        user_query=user_query,
        research_notes=[],
        critique_feedback="",
        initial_gaps=[],
        remaining_gaps=[],
        final_summary="",
        next_agent="",
        research_round=0,
        max_rounds=max_rounds,
    )