#!/usr/bin/env python3
"""Scan text files for common secret patterns without printing full secret values."""
import re
import sys
from pathlib import Path

RULES = {
    "AWS Access Key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Private Key Block": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "Generic API/Bearer Token": re.compile(r"(?i)(?:api_key|secret|token|password)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"]"),
    "GitHub Token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
}

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}


def redact(val: str) -> str:
    return val[:6] + "..." + val[-3:] if len(val) > 12 else "***"


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    findings = 0
    for path in root.rglob("*"):
        if any(p in SKIP_DIRS for p in path.parts) or not path.is_file():
            continue
        if path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for rule, pattern in RULES.items():
                for match in pattern.finditer(line):
                    findings += 1
                    print(f"[{rule}] {path}:{lineno} -> {redact(match.group(0))}")

    print(f"\nScan complete. Total findings: {findings}")


if __name__ == "__main__":
    main()
