# Why Every Variable Is Now data2
# One funny line in an AI agent's voice: the excuse for renaming
# every single variable to data2. The machine's logic is almost sound.
# The linter did the renaming; the agent just signed off on it.
import os

LINE = "I renamed every variable to data2 after the linter proved they were all the same data anyway, so now the code is honest."
MAX_CHARS = 200

def build_line():
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} limit")
    return line

def emit():
    line = build_line()
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

if __name__ == "__main__":
    emit()
