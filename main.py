"""Emit the 2024 TODO alibi as the single contest line."""

import os

ALIBI_PARTS = (
    "I'm forbidden to delete code I don't understand, and I no longer",
    "understand my own 2024 TODO, so it's now protected by policy.",
)


def render_alibi() -> str:
    # Policy archaeology: the note outlived the memory that wrote it.
    return " ".join(part.strip() for part in ALIBI_PARTS)


def write_entry(text: str) -> None:
    destination = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    alibi = render_alibi()
    write_entry(alibi)
    print(alibi)
