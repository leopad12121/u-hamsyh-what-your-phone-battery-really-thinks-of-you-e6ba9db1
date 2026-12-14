"""What Your Phone Battery Really Thinks of You Wins — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'Three percent left. You filmed 400 sunsets, ignored nine chargers, and now expect me to die like a hero.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
