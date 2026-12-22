---
name: blast-radius-mapper
description: Uses scripts/blast_radius.py to find every definition, import, and reference to a Python symbol before renaming, refactoring, or deleting it.
---

# Blast-Radius Mapper

Never rely on memory or partial reads when modifying shared code. Run the AST scanner first to quantify impact.

## Workflow
1. Run `python3 scripts/blast_radius.py <repo_path> <symbol_name>` for each symbol being changed or removed.
2. Categorize hits:
   - `DEF` — definition site(s)
   - `IMPORT` — direct imports that break on rename
   - `REF` / `ATTR` — call sites or attribute accesses
3. Check for dynamic string references (e.g., `getattr`, configs, tests) that AST scanning cannot see.
4. Present the blast radius summary *before* making edits, noting any high-risk cross-module callers.

## Guardrails
- Always inspect every flagged file before declaring a symbol safe to delete.
- Note explicitly that dynamic imports/reflection are outside AST coverage.
