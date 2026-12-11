import os

# Naming a new AI agent makes the intended first-day reader explicit.
# Removing chat history turns a vague handoff goal into a practical check.
# The second sentence asks the agent to repair the gaps that check reveals.
ENTRY = "New AI agent: read your first handoff without the chat history. Add what the next agent would have to ask you."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
