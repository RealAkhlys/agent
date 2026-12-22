# Agent Skills Pack

A curated collection of **15 portable Agent Skills** built on the standard `SKILL.md` format—combining workflow, review, taste, and adversarial skills with **4 deterministic Python tool-backed skills**.

---

## Prompt & Workflow Skills (11)

| Skill | Category | What it does |
| :--- | :--- | :--- |
| `anti-slop-taste-enforcer` | Creative / UI | Bans generic AI clichés, predictable layouts, and bland phrasing; enforces intentional, opinionated taste. |
| `context-budget-compressor` | Workflow | Distills long conversations or debugging threads into a crisp, high-signal handoff snapshot. |
| `overnight-failure-clusterer` | Ops / CI | Groups noisy build/CI failures by root-cause signature and correlates them with recent commits. |
| `pre-mortem-adversary` | Risk / Strategy | Assumes a project failed 6 months post-launch and works backward to uncover single points of failure today. |
| `second-order-simulator` | Strategy | Simulates downstream stakeholder reactions and feedback loops before shipping a change. |
| `self-critique-simplifier` | Quality | Runs a mandatory second-draft pass to cut bloat, dead code, and filler before presenting output. |
| `silent-regression-detective` | Reliability | Audits dependency bumps, configs, and passing refactors for subtle semantic changes tests missed. |
| `skill-writer` | Meta | Interviews you about a repeatable workflow and generates a clean, ready-to-install `SKILL.md`. |
| `socratic-design-refiner` | Product | Asks targeted clarifying questions to turn vague ideas into edge-case-hardened specs before coding. |
| `tdd-enforcer` | Engineering | Enforces strict Red-Green-Refactor (write failing tests first, implement minimum, then refactor). |
| `visual-verification-loop` | Frontend | Renders UI changes in a headless browser, inspects screenshots visually, and fixes defects automatically. |

---

## Tool-Backed Skills with Python Scripts (4)

These skills execute zero-dependency Python standard-library scripts inside `scripts/` for deterministic, reliable results.

| Skill | Script | What it does |
| :--- | :--- | :--- |
| `blast-radius-mapper` | `scripts/blast_radius.py` | Uses Python `ast` to map every definition, import, and reference of a symbol before you edit or delete it. |
| `git-hotspot-forensics` | `scripts/hotspots.py` | Analyzes git history to surface high-churn files and hidden co-change couplings (files that break together). |
| `log-signature-dedup` | `scripts/dedup_logs.py` | Strips timestamps, UUIDs, IPs, and hex IDs to collapse massive logs into ranked unique error signatures. |
| `secret-hygiene-auditor` | `scripts/scan_secrets.py` | Scans repositories for hardcoded API keys, tokens, and private key blocks (with redacted output). |

---

## Installation

### 1. Copy into a single project
```bash
cp -r skills/* /path/to/your-project/.claude/skills/
