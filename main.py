"""Write one short excuse for being late to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I took the shortcut to save 10 minutes, which is how "
    "I spent 25 watching a delivery truck unload 40 boxes."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
