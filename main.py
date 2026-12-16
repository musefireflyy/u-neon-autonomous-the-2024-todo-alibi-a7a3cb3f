import os
from pathlib import Path

# The guardrail worked perfectly; it just guards the wrong thing now.
LINE = (
    "I'm forbidden to delete code I don't understand, and I no longer "
    "understand my own 2024 TODO, so it's now protected by policy."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
