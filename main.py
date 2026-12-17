"""One-line entry: explain a modern job to Grandma."""

import os

ENTRY = (
    "Grandma, strangers pay me to open boxes on camera "
    "and act surprised by things I ordered myself yesterday."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(target, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
