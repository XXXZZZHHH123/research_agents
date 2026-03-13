from state import ResearchState
from agents.coordinator import coordinator_agent
from agents.researcher import research_agent
from agents.critic import critic_agent
from agents.summarizer import summarizer_agent


def rule_based_fallback(state: ResearchState) -> str:
    """
    Deterministic fallback if the LLM output is invalid.
    """

    if not state["research_notes"]:
        return "research"

    if not state["critique_feedback"]:
        return "critic"

    if (
        "NEED_MORE_RESEARCH" in state["critique_feedback"]
        and state["research_round"] < state["max_rounds"]
    ):
        return "research"

    return "summarize"


def coordinator_node(state: ResearchState) -> ResearchState:
    """
    Coordinator node:
    - calls coordinator agent
    - validates output
    - applies guardrails
    - writes next_agent into state
    """

    print("\n[Coordinator] deciding next step...")
    try:
        decision = coordinator_agent(state)
    except Exception:
        decision = rule_based_fallback(state)

    valid_decisions = {"research", "critic", "summarize"}

    if decision not in valid_decisions:
        decision = rule_based_fallback(state)

    if state["research_round"] >= state["max_rounds"] and decision == "research":
        decision = "summarize"

    if decision == "research" and state["research_notes"]:
        state["research_round"] += 1

    state["next_agent"] = decision

    print(f"[Coordinator] research_round: {state['research_round']}/{state['max_rounds']}")
    print(f"[Coordinator] decision: {decision}")

    return state


def route_from_coordinator(state: ResearchState) -> str:
    """
    Return the next node name for LangGraph conditional routing.
    """
    return state["next_agent"]


def research_node(state: ResearchState) -> ResearchState:
    print("\n[Research] gathering information...")
    notes = research_agent(state)
    state["research_notes"].append(notes)

    state["critique_feedback"] = ""

    print("[Research] notes collected")
    return state

def critic_node(state: ResearchState) -> ResearchState:
    print("\n[Critic] reviewing research...")

    feedback = critic_agent(state)
    state["critique_feedback"] = feedback

    parsed_items = []
    for line in feedback.splitlines():
        line = line.strip()
        if line.startswith("- "):
            item = line[2:].strip()
            if item.lower() != "none":
                parsed_items.append(item)

    if not state["initial_gaps"]:
        state["initial_gaps"] = parsed_items
        state["remaining_gaps"] = parsed_items
    else:
        state["remaining_gaps"] = parsed_items

    print("[Critic] feedback generated")
    print(f"[Critic] initial_gaps: {state['initial_gaps']}")
    print(f"[Critic] remaining_gaps: {state['remaining_gaps']}")
    return state

def summarizer_node(state: ResearchState) -> ResearchState:
    print("\n[Summarizer] generating final answer...")
    summary = summarizer_agent(state)
    state["final_summary"] = summary
    return state