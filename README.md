# Agent Skills Pack

A curated collection of **21 portable Agent Skills** built on the standard `SKILL.md` format—covering software development, studying & learning, workflow/strategy, taste, and **4 deterministic Python tool-backed skills**.

---

## Software Development & Engineering (6)

| Skill | Category | What it does |
| :--- | :--- | :--- |
| `concurrency-challenger` | Reliability | Simulates parallel execution, double-submits, and out-of-order responses to catch race conditions. |
| `migration-rollback-rehearsal` | Databases | Audits schema and API changes for lock risks, rolling-deploy safety, and verified rollback paths. |
| `minimal-repro-distiller` | Debugging | Strips stubborn, cross-module bugs down to the smallest standalone reproduction snippet. |
| `silent-regression-detective` | Reliability | Audits dependency bumps, configs, and passing refactors for subtle semantic shifts tests missed. |
| `tdd-enforcer` | Engineering | Enforces strict Red-Green-Refactor (write failing tests first, implement minimum, then refactor). |
| `visual-verification-loop` | Frontend | Renders UI changes in a headless browser, audits screenshots against `references/viewport-checklist.md`, and fixes defects. |

---

## Studying & Learning (3)

| Skill | Category | What it does |
| :--- | :--- | :--- |
| `feynman-gap-finder` | Active Recall | Has you explain a concept simply, then flags jargon crutches, skipped logic, and fuzzy mental models. |
| `misconception-trap-generator` | Exam Prep | Turns notes into practice questions where every wrong option mirrors a real student misconception. |
| `prerequisite-mapper` | Diagnostics | Maps the minimal prerequisite chain for a hard topic and pinpoints your exact missing foundation in 3 questions. |

---

## Workflow, Strategy, Quality & Meta (8)

| Skill | Category | What it does |
| :--- | :--- | :--- |
| `anti-slop-taste-enforcer` | Creative / UI | Bans generic AI clichés, predictable layouts, and bland phrasing; enforces intentional, opinionated taste. |
| `context-budget-compressor` | Workflow | Distills long conversations or debugging threads into a crisp, high-signal handoff snapshot. |
| `overnight-failure-clusterer` | Ops / CI | Groups noisy build/CI failures by root-cause signature and correlates them with recent commits. |
| `pre-mortem-adversary` | Risk / Strategy | Assumes a project failed 6 months post-launch and works backward to uncover single points of failure today. |
| `second-order-simulator` | Strategy | Simulates downstream stakeholder reactions and feedback loops before shipping a change. |
| `self-critique-simplifier` | Quality | Runs a mandatory second-draft pass to cut bloat, dead code, and filler before presenting output. |
| `skill-writer` | Meta | Interviews you about a repeatable workflow and generates a clean, ready-to-install `SKILL.md`. |
| `socratic-design-refiner` | Product | Asks targeted clarifying questions to turn vague ideas into edge-case-hardened specs before coding. |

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
