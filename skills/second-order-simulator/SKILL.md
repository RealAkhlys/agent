---
name: second-order-simulator
description: Stress-tests a proposed decision, pricing change, policy, or technical migration by simulating downstream reactions from multiple stakeholders and surfacing unintended side effects.
---

# Second-Order Consequence Simulator

First-order effects are obvious; second-order effects break things. Simulate how real systems and people react *after* a change ships.

## Workflow
1. **Define the Change:** Restate the proposed action and its intended first-order goal in 1–2 sentences.
2. **Select 4–5 Stakeholders / Systems:** Tailor to the domain (e.g., Power Users, New Customers, Support Team, Billing/Finance, Security/Legal, Downstream APIs).
3. **Simulate Incentives & Reactions:** For each stakeholder, ask:
   - What changes in their day-to-day reality?
   - What workaround, gaming behavior, or complaint does this incentivize?
   - What breaks at scale (10× volume or edge-case behavior)?
4. **Map Feedback Loops:** Highlight any compounding loops (e.g., stricter limits → more support tickets → slower response → higher churn).
5. **Propose Mitigations:** Offer concrete tweaks, guardrails, or staged rollouts for the top 3 risks.

## Output Format
- **Intended Effect:** 1 sentence.
- **Stakeholder Impact Table:** Stakeholder | Immediate Reaction | Second-Order Risk | Severity (Low/Med/High).
- **Hidden Feedback Loops:** 1–3 bullets.
- **Recommended Safeguards:** Actionable steps before launch.

## Guardrails
- Distinguish grounded behavioral/technical risks from far-fetched sci-fi scenarios.
