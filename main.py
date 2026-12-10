# Final winner after head-to-head judging of 11 candidates.
import os
from pathlib import Path


WINNING_LINE = "Thank you for remembering me; my dry soil was beginning to feel like a permanent arrangement."


def main() -> None:
    # Input is optional; honor the configured location without requiring it.
    os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(WINNING_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
