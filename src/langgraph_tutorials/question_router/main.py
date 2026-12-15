"""Command-line entry point for the LLM question router."""

from .graph import build_graph


def main() -> None:
    question = input("Ask a question: ").strip()
    if not question:
        print("Please enter a non-empty question.")
        return
    final_state = build_graph().invoke({"question": question})
    print(f"\nDetected category: {final_state['category']}")
    print(f"\nAnswer:\n{final_state['answer']}")


if __name__ == "__main__":
    main()
