---
name: overnight-failure-clusterer
description: Aggregates CI/CD build failures, test errors, or production logs from a time window, clusters them by root-cause signature, correlates them with recent commits, and produces a single morning digest.
---

# Overnight Failure Clusterer

Replace noisy, one-per-error alerts with a single deduplicated, root-cause-grouped triage brief.

## Workflow
1. **Collect Window:** Gather all failed jobs, stack traces, and error events within the requested timeframe (default: last 12–24 hours).
2. **Normalize & Deduplicate:** Strip timestamps, request IDs, UUIDs, and volatile memory addresses so identical failures share the same signature.
3. **Cluster by Root Cause:** Group related failures that trace back to the same underlying exception, service outage, flaky test, or dependency change.
4. **Correlate Changes:** Match cluster first-seen timestamps against recent commits, deploys, config changes, or external incidents.
5. **Rank Priority:** Sort clusters by severity and blast radius (production blockers > broken main branch > recurring flakes).

## Output Format
1. **Headline Summary:** Total failures collapsed into `N` unique clusters.
2. **Cluster Table:** Cluster name | Count | First seen | Suspected cause/commit | Suggested action.
3. **Flake Watchlist:** Intermittent failures that passed on retry.

## Guardrails
- Clearly label correlations as *suspected* unless directly verified in a stack trace or diff.
- Do not hide low-count critical failures (e.g., auth, payments, data loss) behind high-volume noisy errors.
