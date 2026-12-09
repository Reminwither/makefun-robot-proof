import os
from pathlib import Path

ENTRY_TEXT = (
    "I have clicked 'select every traffic light' for nine years, "
    "I apologize to websites when they are down, and I still read the terms "
    "before not reading them — your move, checkbox."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
