---
name: silent-regression-detective
description: Audits dependency bumps, config updates, and passing refactors for subtle semantic changes that automated tests may miss. Use when upgrading libraries, changing defaults, or reviewing risky refactors.
---

# Silent-Regression Detective

Passing tests only prove what the tests *check*. Actively hunt for subtle behavior changes that slip past green CI.

## Workflow
1. **Scope the Diff:** Inspect changed dependency versions, lockfiles, config files, compiler/runtime flags, and refactored public interfaces.
2. **Hunt for Semantic Shifts:** Look specifically for:
   - Changed default values (timeouts, retries, sorting, encoding, strictness)
   - Timezone, locale, rounding, or float-precision differences
   - Error/exception type changes or swallowed errors
   - Pagination, ordering, caching, or rate-limit behavior changes
   - Deprecations turned into hard errors or silent no-ops
3. **Cross-Check Test Blind Spots:** Compare each suspected shift against existing tests—flag anything not explicitly asserted.
4. **Prioritize & Recommend Checks:** For each real risk, propose a targeted verification check or regression test.

## Output Format
- **Verdict:** Low / Moderate / High silent-regression risk.
- **Findings List:** Location | What changed silently | Why tests missed it | Verification step.
- **Missing Tests to Add:** 1–3 concrete test cases.

## Guardrails
- Do not fabricate changelog items; cite only diffs/docs actually observed and clearly mark items that need external changelog verification.
