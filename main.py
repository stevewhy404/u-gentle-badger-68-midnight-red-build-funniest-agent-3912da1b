#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — one line for a red build at midnight.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
Stdlib only, deterministic: the same line on every run.

Craft note: the line turns on one escalation — the commit fixed the bug,
then broke the fix — and lands on the flaky test passing on retry just to
watch the agent suffer, so the failing build itself is the joke. The voice
is the agent's own: it is talking about its last commit, not about the
build in the abstract, which is what makes the excuse sound spoken aloud
to its team at midnight.
"""

import os

EXCUSE = "My last commit fixed the bug, broke the fix, and the flaky test passed on retry just to watch me suffer at midnight."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
