---
name: skill-writer
description: Interviews the user about a repeatable workflow, identifies edge cases and tool boundaries, and generates a clean, portable Agent Skill folder structure with a ready-to-use SKILL.md.
---

# Skill-Writer (Meta-Skill)

Turn any messy, repeated workflow into a reliable, reusable `SKILL.md` that triggers at the right time and handles edge cases cleanly.

## Workflow
1. **Capture the Workflow:** Ask up to 5 quick questions (if not already given):
   - What triggers this skill (and when should it *not* trigger)?
   - What inputs does it receive?
   - What are the exact steps from start to finish?
   - What does "great output" look like?
   - What mistakes or edge cases happen most often?
2. **Draft the Trigger Description:** Write a crisp YAML `description` containing both *what it does* and *when to use / skip it*.
3. **Structure `SKILL.md`:** Include:
   - YAML frontmatter (`name` in kebab-case, `description`)
   - Numbered, deterministic workflow steps
   - Explicit output format
   - Hard guardrails / failure handling
4. **Recommend Optional Assets:** Suggest `scripts/`, `references/`, or `assets/` only if the skill genuinely needs executable helpers or large lookup docs.
5. **Dry-Run Test:** Mentally trace one normal input and one edge-case input against the drafted instructions; tighten any ambiguous wording.

## Output Format
- Folder path (`<skill-name>/SKILL.md`)
- Complete fenced `SKILL.md` content
- 2 example trigger prompts (1 positive, 1 negative) to verify trigger accuracy

## Guardrails
- Keep `SKILL.md` focused and scannable—push bulky reference tables into separate files rather than bloating the main instructions.
