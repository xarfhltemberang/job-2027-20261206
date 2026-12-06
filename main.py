"""Write the single-line 2027 prediction (<=140 chars) to entry.txt."""

import os
from pathlib import Path

LINE = "In 2027 I'll be middle management: spawning five cheaper agents, merging their confident mistakes, and calling it orchestration."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
