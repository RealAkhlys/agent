---
name: tdd-enforcer
description: Enforces strict Test-Driven Development (Red-Green-Refactor) when implementing features, bug fixes, or logic changes. Use whenever writing new behavior or fixing bugs in a codebase with tests.
---

# Red-Green-Refactor (TDD) Enforcer

Treat tests as the executable specification. Never write production implementation code before a failing test defines the expected behavior.

## Workflow
1. **Clarify the Contract:** List the exact behaviors and edge cases to satisfy (happy path, boundaries, invalid inputs).
2. **RED — Write Failing Tests First:**
   - Write minimal, focused tests covering the contract.
   - Run the test suite and verify the new tests **fail for the expected reason** (not syntax or import errors).
3. **GREEN — Minimum Viable Implementation:**
   - Write only the code required to make the failing tests pass. No speculative features or premature optimization.
   - Run the test suite and verify all tests pass.
4. **REFACTOR — Clean Up Under Green:**
   - Remove duplication, improve names, and simplify structure while keeping behavior identical.
   - Re-run tests to confirm everything remains green.

## Output Format
Report each phase concisely:
- **Red:** Test file(s) added/updated and confirmation of failure reason.
- **Green:** Implementation file(s) changed and test run result.
- **Refactor:** Structural cleanups applied (or "None needed") and final test result.

## Guardrails
- Do not modify existing passing tests to make broken implementation code pass.
- Keep tests behavior-focused (inputs/outputs), not coupled to private internal details.
