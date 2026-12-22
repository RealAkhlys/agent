---
name: minimal-repro-distiller
description: Strips a complex bug report or failing app down to the smallest standalone reproduction script, test case, or snippet that still triggers the exact same error. Use when debugging stubborn, intermittent, or cross-module bugs.
---

# Minimal Repro Distiller

Isolate the bug before trying to fix it. A 15-line reproduction reveals the root cause faster than reading 50 files.

## Workflow
1. **Pin the Exact Failure Signal:** Record the exact error message, status code, or wrong output.
2. **Cut Layers Systematically:** Strip away unrelated components one layer at a time (UI → network → framework middleware → DB → core logic), mocking or hardcoding inputs.
3. **Shrink the Input:** Reduce the triggering payload, list, or config to the smallest case that still fails.
4. **Verify Both Sides:** Confirm the minimal snippet **fails identically** with the bug and **passes** once the suspected trigger is removed.
5. **Pinpoint the Cause:** State the exact root cause revealed by the repro and propose the smallest fix.

## Output Format
- **Minimal Repro:** Self-contained code block + exact command to run it
- **Expected vs. Actual:** 1 line each
- **Root Cause & Fix:** Brief explanation tied directly to the repro

## Guardrails
- Do not call a repro complete if it produces a *different* error than the original bug.
