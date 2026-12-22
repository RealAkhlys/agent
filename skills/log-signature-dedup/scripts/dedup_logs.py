#!/usr/bin/env python3
"""Collapse noisy log files into deduplicated error signatures."""
import re
import sys
from collections import Counter
from pathlib import Path

PATTERNS = [
    (re.compile(r"\b\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?Z?\b"), "<TS>"),
    (re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b"), "<UUID>"),
    (re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?\b"), "<IP>"),
    (re.compile(r"\b0x[0-9a-fA-F]+\b"), "<HEX>"),
    (re.compile(r"\b\d{5,}\b"), "<NUM>"),
]


def normalize(line: str) -> str:
    s = line.strip()
    for regex, token in PATTERNS:
        s = regex.sub(token, s)
    return s


def main():
    if len(sys.argv) < 2:
        print("Usage: dedup_logs.py <log_file>")
        sys.exit(1)

    path = Path(sys.argv[1])
    counts = Counter()
    samples = {}
    total = 0

    with path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if not line.strip():
                continue
            total += 1
            sig = normalize(line)
            counts[sig] += 1
            samples.setdefault(sig, line.strip()[:180])

    print(f"Collapsed {total} lines into {len(counts)} unique signatures.\n")
    for sig, count in counts.most_common(20):
        print(f"[{count:>5}x] {sig}")
        print(f"         e.g. {samples[sig]}")


if __name__ == "__main__":
    main()
