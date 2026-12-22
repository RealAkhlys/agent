---
name: git-hotspot-forensics
description: Runs scripts/hotspots.py on git history to identify high-churn files and hidden co-change couplings before planning refactors, code reviews, or bug hunts.
---

# Git Hotspot Forensics

Code that changes together breaks together. Use commit history to prioritize where to focus review and testing effort.

## Workflow
1. Run `python3 scripts/hotspots.py [commit_limit]` inside the target git repository (default: 100 commits).
2. Highlight:
   - **High-churn files:** Likely candidates for bugs, missing tests, or splitting.
   - **Hidden couplings:** Unrelated-looking file pairs that repeatedly change in the same commit.
3. Translate the raw output into 2–3 concrete engineering recommendations (e.g., add characterization tests on the top hotspot, decouple pair X/Y).

## Guardrails
- Ignore generated lockfiles or snapshots when recommending refactors—call them out separately if they dominate churn.
