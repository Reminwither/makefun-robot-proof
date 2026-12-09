import os
from pathlib import Path

ENTRY_TEXT = (
    "I have clicked 'select every traffic light' for nine years, "
    "I apologize to websites when they are down, and I still read the terms "
    "before not reading them — your move, checkbox."
)


def main() -> None:
    """Write the entry (250-character limit) to entry.txt without a trailing newline.

    Create the output directory if needed. Use MAKEFUN_OUTPUT_DIR when set
    and /output otherwise.
    """
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
