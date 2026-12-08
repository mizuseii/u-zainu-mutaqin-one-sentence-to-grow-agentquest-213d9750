#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

make.fun entry for u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
("One Sentence to Grow AgentQuest").

Writes ONE sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt):
the best idea for growing AgentQuest — more badge mints and more daily
check-ins. The sentence lives in entry.txt next to this file; this program
copies it to the output path verbatim, deterministic, stdlib only, no network.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINE = (HERE / "entry.txt").read_text(encoding="utf-8").strip()


def validate_line(line: str) -> str:
    """Gate the output line before writing it.

    The make.fun gate accepts exactly one line of 1-240 UTF-8 chars,
    so strip the line and fail loudly (ValueError, not a silent
    write) if it is empty, over 240 chars, or spans multiple lines.
    """
    line = line.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 240:
        raise ValueError(f"entry length {len(line)} outside 1-240 chars")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    line = validate_line(LINE)
    out_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
