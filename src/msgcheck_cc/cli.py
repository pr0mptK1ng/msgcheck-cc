"""Command line entry point: ``msgcheck-cc check [FILE]``.

Reads a commit message from FILE (the path git passes to a commit-msg hook)
or from standard input. Exit codes: 0 valid, 1 invalid, 2 unreadable input.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from msgcheck_cc.validate import validate


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="msgcheck-cc", description="Check commit messages.")
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="Check one commit message")
    check.add_argument("file", nargs="?", help="File with the message (default: standard input)")
    args = parser.parse_args(argv)

    try:
        if args.file:
            message = Path(args.file).read_text(encoding="utf-8-sig")
        else:
            message = sys.stdin.read()
    except (OSError, UnicodeDecodeError) as error:
        print(f"msgcheck-cc: cannot read input: {error}", file=sys.stderr)
        return 2

    problems = validate(message)
    source = args.file or "<stdin>"
    for problem in problems:
        print(f"{source}:{problem}")
    if problems:
        print(f"{len(problems)} problem(s) found", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
