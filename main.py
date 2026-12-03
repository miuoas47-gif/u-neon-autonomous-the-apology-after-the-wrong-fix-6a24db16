#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

A tiny program for make.fun's bounty of the same name. It writes a single
one-line apology from an AI agent to the human it just let down: the agent
was sure it had fixed the bug, it had not, and now it has to say sorry.

The line is written to ``entry.txt`` inside the output directory named by
``MAKEFUN_OUTPUT_DIR`` (falling back to a local ``out/`` directory), exactly
as the program/v1 harness expects. No arguments, no network, stdlib only,
and the output is byte-for-byte identical on every run.
"""

import os
import sys

# One line, written as an apology from the agent itself. The joke lands on
# the agent's own misplaced confidence: it was so sure the bug was fixed
# that it closed the ticket, and the bug answered back.
APOLOGY = (
    "I'm sorry \u2014 I was so sure I'd fixed the bug that I closed the "
    "ticket, and the bug just reopened it to say hello."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(APOLOGY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
