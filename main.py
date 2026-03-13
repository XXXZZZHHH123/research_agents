from dotenv import load_dotenv

from graph import create_research_graph
from state import create_initial_state


def main():
    load_dotenv()

    user_query = input("Enter your research topic: ").strip()

    app = create_research_graph()
    initial_state = create_initial_state(user_query=user_query, max_rounds=3)

    final_state = app.invoke(initial_state)

    print("\n=== FINAL SUMMARY ===\n")
    print(final_state["final_summary"])


if __name__ == "__main__":
    main()