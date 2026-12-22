---
name: visual-verification-loop
description: Builds or modifies UI/web pages, renders them in a headless browser, inspects screenshots with vision, and fixes visual defects before responding. Use for frontend changes, HTML/CSS layouts, and UI bug fixes.
---

# Visual Verification Loop

Never assume UI code looks correct from source code alone. Always render, capture, visually inspect, and iterate.

## Workflow
1. **Start / Locate the Target:** Ensure the dev server or static file is reachable at a local URL.
2. **Capture Baseline Screenshots:** Use browser automation (e.g., Playwright) to render across the standard viewports listed in `references/viewport-checklist.md` (at minimum desktop `1440×900` and mobile `390×844`), waiting for fonts, images, and network idle.
3. **Visual Audit:** Read `references/viewport-checklist.md` and audit every screenshot against it—checking layout/spacing, typography, contrast, media, interactive elements, and runtime health.
4. **Fix & Re-Verify:** Edit the source CSS/HTML/components to resolve every defect found, reload, and capture new screenshots. Repeat up to 3 cycles until clean.
5. **Check Console Errors:** Confirm zero uncaught runtime errors or 404 asset failures during render.

## Output Format
- **Viewports Checked:** List sizes tested.
- **Issues Found & Fixed:** Brief before/after bullet list.
- **Final Visual Status:** Pass or remaining known limitation.

## Guardrails
- Do not report a UI change as "verified" if browser rendering was skipped or failed.
- Remove temporary screenshot artifacts before finishing unless the user asked to keep them.
