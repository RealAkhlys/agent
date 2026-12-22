---
name: migration-rollback-rehearsal
description: Audits database schema migrations and API contract changes for backward compatibility, lock risks, and safe rollback paths before applying them. Use when writing SQL/ORM migrations, altering columns, or changing shared API payloads.
---

# Migration Rollback Rehearsal

Treat every schema or contract change as if the app deployment running alongside it could fail and roll back halfway through.

## Workflow
1. **Classify the Change:** Label the change as *additive* (safe), *modifying* (risky), or *destructive* (drop/rename/type shrink).
2. **Simulate Rolling Deploy:** Check what happens while **old app code** reads/writes the **new schema** and vice versa.
3. **Check Locking & Data Volume:** Flag operations that rewrite large tables, acquire exclusive locks, or backfill millions of rows in a single transaction.
4. **Enforce Expand-and-Contract:** If the change is destructive or breaking, split it into safe steps:
   - *Step 1 (Expand):* Add new nullable column/table; dual-write if needed.
   - *Step 2 (Backfill):* Populate old rows in small batches.
   - *Step 3 (Switch & Contract):* Cut reads over, verify, then drop old column in a later deploy.
5. **Verify the Down Path:** Write or audit the rollback script to confirm it actually restores state without silent data loss.

## Output Format
- **Risk Rating:** Safe / Caution / Breaking
- **Failure Scenario:** Exact way an old deploy or rollback would break today
- **Safe Migration Plan:** Step-by-step sequence + verified rollback note

## Guardrails
- Never recommend dropping or renaming a live column in the same deploy that stops referencing it.
