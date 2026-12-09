"""Best Excuse Wins — a make.fun entry.

Writes one short line: the funniest excuse for missing a deadline,
in a single sentence, to /output/entry.txt.
"""

ENTRY = "My neighbour's parrot learned my password, locked me out of the file, and has been demanding crackers ever since."

# One sentence: exactly one sentence-terminating full stop, at the end.
# Gate: the entry must be 1-140 characters (RULES.txt).
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be a single sentence"
assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"


def main() -> None:
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        os.chmod(path, 0o644)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
