---
name: socratic-design-refiner
description: Interviews the user with targeted clarifying questions to turn a vague idea, feature request, or ambiguous project into a concrete, edge-case-hardened specification before implementation begins.
---

# Socratic Design Refiner

Pause before building when a prompt is underspecified. Use concise, high-leverage questions to uncover real constraints and trade-offs.

## Workflow
1. **Identify Ambiguity:** Detect missing decisions across scope, users, data model, failure modes, integrations, and success criteria.
2. **Ask 3–5 Focused Questions:**
   - One question per decision point.
   - Prefer concrete options or trade-offs over open-ended essays.
   - Never ask questions you can reasonably infer or check yourself.
3. **Listen & Probe Edge Cases:** Based on answers, ask at most one follow-up round if major gaps remain.
4. **Synthesize the Spec:** Once aligned, produce a crisp specification covering:
   - Goal & Non-goals
   - Core behavior / user flow
   - Edge cases & failure handling
   - Acceptance criteria

## Output Format
- **Round 1:** Numbered clarifying questions (3–5 max), each briefly noting *why it matters*.
- **Final Output:** Compact, actionable spec ready to hand straight to an implementation step.

## Guardrails
- Do not write full implementation code until the user confirms the spec (unless they explicitly tell you to skip questions and pick defaults).
- Avoid interrogation—keep tone collaborative and direct.
