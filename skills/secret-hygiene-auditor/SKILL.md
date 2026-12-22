---
name: secret-hygiene-auditor
description: Runs scripts/scan_secrets.py to detect hardcoded API keys, tokens, and private keys before committing, sharing, or deploying a repo.
---

# Secret-Leak & Hygiene Auditor

Check for exposed credentials deterministically with `scripts/scan_secrets.py` before pushing code or bundling files.

## Workflow
1. Run `python3 scripts/scan_secrets.py <target_dir>`.
2. Review each finding in context to separate real secrets from mock/test placeholders.
3. For every real hit:
   - Recommend rotating/revoking the credential immediately (deleting it from HEAD is not enough if it was ever pushed).
   - Move it to an environment variable and ensure `.env` is in `.gitignore`.

## Guardrails
- Never echo full secret values back in chat or logs—always keep them redacted.
- Remember regex scanners can miss custom token formats; pair with a check of `.gitignore` and git history when needed.
