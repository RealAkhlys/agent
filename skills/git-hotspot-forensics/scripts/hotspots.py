#!/usr/bin/env python3
"""Analyze recent git history for high-churn files and hidden co-change pairs."""
import subprocess
import sys
from collections import Counter
from itertools import combinations


def run_git(args):
    out = subprocess.check_output(["git"] + args, text=True, stderr=subprocess.DEVNULL)
    return out.splitlines()


def main():
    limit = sys.argv[1] if len(sys.argv) > 1 else "100"
    lines = run_git(["log", f"-n{limit}", "--name-only", "--pretty=format:__COMMIT__"])

    commits = []
    current = []
    for line in lines:
        if line == "__COMMIT__":
            if current:
                commits.append(sorted(set(current)))
            current = []
        elif line.strip():
            current.append(line.strip())
    if current:
        commits.append(sorted(set(current)))

    churn = Counter()
    pairs = Counter()
    for files in commits:
        for f in files:
            churn[f] += 1
        if len(files) <= 15:  # ignore massive bulk formatting commits
            for a, b in combinations(files, 2):
                pairs[(a, b)] += 1

    print(f"Analyzed {len(commits)} commits.\n")
    print("TOP CHURN FILES:")
    for f, count in churn.most_common(10):
        print(f"  {count:>3}  {f}")

    print("\nTOP CO-CHANGE PAIRS (coupled files):")
    for (a, b), count in pairs.most_common(10):
        if count >= 2:
            print(f"  {count:>3}  {a}  <->  {b}")


if __name__ == "__main__":
    main()
