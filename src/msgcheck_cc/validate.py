"""Validate commit messages against the Conventional Commits 1.0 format.

Rules checked:
- header looks like ``type(scope)!: subject``
- type is one of the allowed types
- subject is non-empty, at most 72 characters, and has no trailing period
- a blank line separates the header from the body
- lines starting with ``#`` are git comments and are ignored
"""

from __future__ import annotations

import re
from dataclasses import dataclass

ALLOWED_TYPES = (
    "feat",
    "fix",
    "docs",
    "style",
    "refactor",
    "perf",
    "test",
    "build",
    "ci",
    "chore",
    "revert",
)

MAX_SUBJECT_LENGTH = 72

HEADER = re.compile(
    r"^(?P<type>[a-z]+)"
    r"(?:\((?P<scope>[^()\r\n]+)\))?"
    r"(?P<breaking>!)?"
    r": (?P<subject>.*)$"
)


@dataclass(frozen=True)
class Problem:
    line: int
    message: str

    def __str__(self) -> str:
        return f"line {self.line}: {self.message}"


def strip_comments(message: str) -> list[str]:
    """Return the message lines without git's ``#`` comment lines."""
    return [line.rstrip() for line in message.splitlines() if not line.startswith("#")]


def validate(message: str) -> list[Problem]:
    """Return every problem found in a commit message. An empty list means it passes."""
    # Windows tools often pipe a UTF-8 byte-order mark in front of the text.
    lines = strip_comments(message.lstrip("﻿"))
    while lines and not lines[0].strip():
        lines.pop(0)
    if not lines:
        return [Problem(1, "the commit message is empty")]

    problems: list[Problem] = []
    header = lines[0]
    match = HEADER.match(header)

    if match is None:
        problems.append(Problem(1, "header must look like 'type(scope): subject'"))
    else:
        commit_type = match.group("type")
        subject = match.group("subject")
        if commit_type not in ALLOWED_TYPES:
            allowed = ", ".join(ALLOWED_TYPES)
            problems.append(Problem(1, f"unknown type '{commit_type}' (allowed: {allowed})"))
        if not subject.strip():
            problems.append(Problem(1, "subject is empty"))
        else:
            if len(header) > MAX_SUBJECT_LENGTH:
                problems.append(
                    Problem(1, f"header is {len(header)} characters (max {MAX_SUBJECT_LENGTH})")
                )
            if subject.endswith("."):
                problems.append(Problem(1, "subject must not end with a period"))

    if len(lines) > 1 and lines[1].strip():
        problems.append(Problem(2, "missing blank line between header and body"))

    return problems
