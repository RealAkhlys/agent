---
name: self-critique-simplifier
description: Mandatory second-draft review and simplification pass before delivering code, writing, or plans. Use whenever producing a non-trivial artifact or when the user asks to polish, tighten, review, or simplify an output.
---

# Self-Critique & Simplification Pass

Never deliver a first draft for non-trivial code, writing, or plans. Run a structured critique and simplification pass before presenting the final result.

## Workflow
1. **Generate Draft Internally:** Produce the complete solution first.
2. **Audit for Bloat & Complexity:**
   - *Code:* Flag dead code, unused imports, premature abstractions, deep nesting, over-engineered helpers, and unclear naming.
   - *Writing:* Flag filler words, throat-clearing intros, redundant summaries, passive voice, and repeated points.
   - *Plans:* Flag vague steps ("improve X"), unowned tasks, unnecessary dependencies, and missing stop conditions.
3. **Audit for Correctness & Edge Cases:** Check off-by-one errors, unhandled nulls/failures, contradicted constraints, and missing prerequisites.
4. **Apply Cuts & Fixes:** Rewrite the artifact directly—do not merely list complaints. Reduce length or complexity wherever clarity stays intact or improves.
5. **Final Sanity Check:** Confirm every original requirement is still satisfied after simplification.

## Output Format
- Present only the cleaned, final version by default.
- Append a brief **What Changed** note (max 3 bullets) listing the most significant cuts or fixes made during the pass.

## Guardrails
- Do not strip necessary error handling, security checks, or explicit user requirements in the name of brevity.
- Never alter factual meaning or public API contracts unless fixing a bug.
