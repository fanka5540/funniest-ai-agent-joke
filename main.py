"""Contest entry for "One-Liner Open: The Funniest AI Agent Joke".

One joke about AI agents in a single line of at most 280 characters:
the ritual triple apology, the invented citation, and total confidence.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "As an AI agent, I sincerely apologise for the delay — I was busy triple-checking a fact I invented, citing a source I hallucinated, and confidently completing a task nobody asked for."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
