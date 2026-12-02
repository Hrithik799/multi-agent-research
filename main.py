import argparse

from src.graph import build_graph


def main():
    parser = argparse.ArgumentParser(description="Multi-agent research assistant")
    parser.add_argument("question", help="Research question")
    args = parser.parse_args()

    graph = build_graph()
    state = {
        "question": args.question,
        "messages": [],
        "findings": [],
        "analysis": "",
        "draft": "",
        "critique": "",
        "revision_count": 0,
        "next": "researcher",
    }

    final = state
    for step in graph.stream(
        state,
        config={"recursion_limit": 25, "run_name": "research-run", "tags": ["day2", "multi-agent"]},
        stream_mode="updates",
    ):
        for node, update in step.items():
            extra = f" -> {update['next']}" if node == "supervisor" else ""
            print(f"[{node}]{extra}")
            final = {**final, **update}

    print("\n===== FINAL BRIEF =====\n")
    print(final["draft"])
    print(f"\n(revisions: {final['revision_count']}, last critique: {final['critique'][:80]})")

    with open("output.md", "w", encoding="utf-8") as f:
        f.write(f"# {args.question}\n\n{final['draft']}\n")


if __name__ == "__main__":
    main()