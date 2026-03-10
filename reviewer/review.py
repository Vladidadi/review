#!/usr/bin/env python3

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def load_system_prompt(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


def main() -> int:
    parser = argparse.ArgumentParser(description="AI review entrypoint (stub).")
    parser.add_argument(
        "--system-prompt",
        default=str(Path("prompts/system_prompt.txt")),
        help="Path to the system prompt text file.",
    )
    parser.add_argument(
        "--diff-file",
        default="-",
        help="Path to diff text file, or '-' to read from stdin.",
    )
    args = parser.parse_args()

    system_prompt = load_system_prompt(Path(args.system_prompt))

    if args.diff_file == "-":
        diff_text = sys.stdin.read()
    else:
        diff_text = Path(args.diff_file).read_text(encoding="utf-8")

    # Stub behavior: print the prompt + diff so wiring can be tested.
    if system_prompt.strip():
        print(system_prompt.rstrip())
        print("\n---\n")
    print(diff_text.rstrip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
