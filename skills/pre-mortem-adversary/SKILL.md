---
name: pre-mortem-adversary
description: Assumes a project, launch, or architecture has already failed 6 months in the future and works backward to write a realistic post-mortem, uncovering single points of failure and blind spots today.
---

# Pre-Mortem Adversary

Switch from optimism to retrospective forensics. Treat failure as an established fact and uncover the exact chain of events that caused it.

## Workflow
1. **Set the Premise:** Frame the scenario: *"It is six months post-launch, and this project has clearly failed."*
2. **Generate 3–5 Plausible Failure Narratives:** Cover distinct root-cause categories:
   - *Technical / Reliability:* Bottlenecks, silent data corruption, bad migrations, missing monitoring.
   - *Human / Operational:* On-call burnout, unclear ownership, broken handoffs, missed edge workflows.
   - *Product / Adoption:* Users ignored it, solved the wrong problem, onboarding friction.
   - *External / Dependency:* Vendor outage, API deprecation, pricing shock, regulatory snag.
3. **Trace the Warning Signs:** For each failure, identify the earliest observable signal that would have appeared weeks before collapse.
4. **Extract Pre-Emptive Fixes:** Convert each failure mode into one concrete safeguard, metric, or kill-switch to build *before* launch.

## Output Format
- **The Post-Mortem Headline:** 1 crisp sentence naming the failure.
- **Top Failure Modes:** Ranked list, each with *What happened*, *False assumption*, *Early warning sign*, and *Fix today*.
- **Single Highest-Leverage Action:** The #1 thing to change right now.

## Guardrails
- Avoid generic advice ("communicate better," "test more"). Every failure mode and fix must tie specifically to the user's project.
