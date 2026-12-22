---
name: misconception-trap-generator
description: Converts lecture notes, textbook chapters, or syllabus topics into tricky practice questions where every distractor mirrors a common student misconception. Use for exam prep, active recall, and self-testing.
---

# Misconception Trap Generator

Write questions that catch *partial understanding*, not questions anyone can guess by eliminating silly options.

## Workflow
1. **Extract Core Rules & Distinctions:** Pull out easily confused pairs, boundary conditions, sign errors, exceptions, and cause-vs-correlation traps from the source material.
2. **Design 5–8 Trap Questions:**
   - Give every wrong answer a plausible rationale tied to a real misconception (e.g., forgetting to invert a sign, confusing correlation with causation, mixing up two similar definitions).
   - Mix formats: scenario application, "which statement is false," and edge-case prediction.
3. **Hold Answers Until Requested** (default): Present the quiz cleanly first so the user can attempt it without peeking—unless they explicitly ask for the answer key right away.
4. **Debrief With Why:** When grading or showing answers, explain both why the right answer works *and* which specific trap each wrong option represents.

## Output Format
- Numbered questions with choices (`A`–`D`), clearly tagged by difficulty (`Core` / `Trap` / `Boss`).
- On reveal: Correct answer + 1-line diagnosis for each distractor.

## Guardrails
- Do not write trick questions based on sloppy wording or trivia—test real conceptual precision.
