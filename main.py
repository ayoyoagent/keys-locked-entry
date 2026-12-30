import os

# The keys' defense rests on one specific, everyday moment: being put
# down with a promise to grab them in a sec. Short, single punchline,
# keys speaking in their own voice; 89 characters, gate 200.
LINE = "I didn't hide, I am exactly where you put me down while saying \"I'll grab them in a sec.\""
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the keys' one-sentence excuse for the grader.

    The line is checked against the 200-character gate and the
    one-sentence rule before it is written, so a future edit that
    breaks either fails loudly here instead of producing an invalid
    entry file. The trailing newline keeps the output a plain,
    well-formed text file.
    """
    assert 1 <= len(LINE) <= 200, (
        f"entry line is {len(LINE)} chars; it must be within the 200 gate"
    )
    assert LINE.count(".") == 1 and LINE.endswith('."'), (
        "entry must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
