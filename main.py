"""Explain unboxing videos to Grandma in a single sentence."""

import os

ENTRY = (
    "Grandma, strangers pay me to open boxes on camera "
    "and act surprised by things I ordered myself yesterday."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(entry_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
