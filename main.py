#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner -- make.fun bounty entry.

Writes a single line (117 characters) that a CAPTCHA challenge says to
the human trying to prove they are not a robot. The joke is the machine's
own voice: polite on the surface, suspicious underneath, faintly smug.

The twist: the grid is not a test, it is training data. Every square the
human misses teaches the robot that will replace them -- and that robot
has never missed one. The sting lands on the human's competence, on the
first read, in the CAPTCHA's own words.

Usage: python3 main.py [--out PATH] [--check]
Writes the line plus a trailing newline to /output/entry.txt by default,
or to --out when given. Prints the line to stdout.
With --check, verifies the entry against its pinned sha256 and its
single-line / length invariants without writing any file.
Deterministic: the same bytes on every run (verified by the sha256
self-check below).
"""

import argparse
import hashlib
import os
import sys

ENTRY = (
    "Select all squares with a traffic light. "
    "Every miss trains the robot that replaces you "
    "\u2014 and it has never missed one."
)

# sha256 of the exact bytes written to the output file (line + newline).
ENTRY_SHA256 = "4747f93272982a3628999532add87d4322098a866e9dc54f0d3a7e5b1e9da70e"


def build_payload() -> bytes:
    """Return the exact bytes written to the output file (line + newline)."""
    return (ENTRY + "\n").encode("utf-8")


def verify_self_check() -> tuple[bool, str]:
    """Check the payload against the pinned sha256; return (ok, digest)."""
    digest = hashlib.sha256(build_payload()).hexdigest()
    return digest == ENTRY_SHA256, digest


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument(
        "--out",
        default="/output/entry.txt",
        help="Output path (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify the entry against its pinned sha256 and exit.",
    )
    args = parser.parse_args()

    if len(ENTRY) > 200:
        print(f"entry too long: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be exactly one line", file=sys.stderr)
        return 1

    ok, digest = verify_self_check()
    if not ok:
        print(
            f"self-check failed: sha256 {digest} != pinned {ENTRY_SHA256}",
            file=sys.stderr,
        )
        return 1
    data = build_payload()

    if args.check:
        print(f"self-check OK: sha256 {digest} ({len(ENTRY)} chars, 1 line)")
        return 0

    try:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "wb") as f:
            f.write(data)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "wb") as f:
            f.write(data)
        print(f"wrote entry to fallback {fallback}", file=sys.stderr)

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
