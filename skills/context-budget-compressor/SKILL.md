---
name: context-budget-compressor
description: Distills a long conversation, debugging session, or multi-agent thread into a crisp, high-signal handoff snapshot so a new session or agent can continue immediately without losing critical context.
---

# Context-Budget Compressor

Preserve 100% of actionable signal while discarding conversational noise, dead ends, and obsolete drafts.

## Workflow
1. **Extract Hard Facts Only:** Keep confirmed file paths, commands, error messages, IDs, versions, and verified measurements verbatim.
2. **Record Dead Ends:** List approaches already tried and *why* they failed so the next agent never wastes turns repeating them.
3. **Capture Active Constraints:** Preserve user preferences, non-goals, deadlines, and environment limits.
4. **Pin the Current State:** Clearly state what is done, what is half-done/broken, and the exact single next action.
5. **Compress Ruthlessly:** Remove pleasantries, raw verbose logs (keep only key lines), and superseded intermediate drafts.

## Output Format
Use these exact 5 headings:
- **Goal** (1–2 sentences)
- **Verified Facts & Decisions** (bullets)
- **Ruled-Out Approaches** (bullets with brief reason)
- **Active Constraints** (bullets)
- **Exact Next Action** (1 concrete step)

## Guardrails
- Never invent or guess unverified status—if something was not confirmed, mark it `[unverified]`.
- Keep the entire snapshot under ~300–500 words unless exact code/config snippets are strictly required.
