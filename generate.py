"""Contest entry for "One-Liner Open: The Funniest AI Agent Joke".

The brief: one joke about AI agents in a single line of at most 280
characters, built on how these systems talk, reason and confidently
get things wrong. My angle is the recursive planner: the agent reads
the instructions, plans, plans the plan, delegates both plans to
sub-agents, and emerges from the whole apparatus having forgotten the
one thing it was told at the start. Total elapsed time: nine minutes.
Total work done: the question.
Running this writes the line to /output/entry.txt (UTF-8, with a
trailing newline) for the grader.
"""

import os

# The entry: one sentence, four beats of escalation, one deadpan landing.
LINE = "My agent read the instructions, made a plan, made a plan for the plan, delegated both plans to sub-agents, and then asked me what we were doing again."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    """Write text plus a newline to path, making parent folders first."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
