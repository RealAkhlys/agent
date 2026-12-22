---
name: log-signature-dedup
description: Runs scripts/dedup_logs.py to compress massive log files into ranked unique signatures before diagnosing incidents or summarizing failures.
---

# Log Signature Deduplicator

Always compress large logs deterministically with Python before analyzing them in natural language.

## Workflow
1. Execute `python3 scripts/dedup_logs.py <log_file>`.
2. Review the top 20 signatures **and** scan for low-frequency critical keywords (`FATAL`, `OOM`, `auth`, `timeout`, `deadlock`, `corrupt`).
3. Summarize the incident using a compact table: Signature | Count | Severity | Likely Cause | Next Check.

## Guardrails
- Never claim a low-count error is unimportant purely because a noisy warning occurred more often.
- Do not dump raw multi-thousand-line logs into the final answer.
