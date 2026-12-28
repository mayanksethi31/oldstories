"""Run: python -m oldstories.cli. Fictional memories only."""
from .memory import Memory, retrieve

SAMPLE = [
    Memory("fictional-1", "Grandpa loved growing roses in his garden."),
    Memory("fictional-2", "Our family made pancakes on Sunday mornings."),
]

def main():
    print("OldStories — fictional memory demo; not a real person's voice.")
    while True:
        try:
            question = input("Ask about a memory (or quit): ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if question.lower() in {"quit", "exit"}:
            break
        matches = retrieve(question, SAMPLE)
        if not matches:
            print("No matching recorded story.")
        for memory in matches:
            print(f"[{memory.source}] {memory.story}")
        print("These are fictional stored examples, not a message from a person.\n")

if __name__ == "__main__":
    main()
