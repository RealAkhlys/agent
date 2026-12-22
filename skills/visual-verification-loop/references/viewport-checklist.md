# Viewport & Visual Verification Checklist

Use this checklist when auditing rendered screenshots in `visual-verification-loop`.

## Standard Viewports
- **Desktop:** `1440×900` (primary wide layout)
- **Laptop / Narrow Desktop:** `1280×720` (checks wrapping and header crowding)
- **Tablet:** `768×1024` (checks grid collapse points)
- **Mobile:** `390×844` (primary phone layout; checks overflow and tap targets)

## Layout & Spacing
- [ ] Zero horizontal scrolling on any viewport (especially mobile `390×844`)
- [ ] No overlapping text, buttons, icons, or sticky headers covering content
- [ ] Consistent padding, margins, and alignment along a clean grid
- [ ] Modals, dropdowns, and tooltips stay fully inside the viewport bounds

## Typography & Readability
- [ ] Custom fonts loaded properly (no unexpected fallback font flash)
- [ ] Body text is legible (typically `>= 14–16px` on mobile)
- [ ] Sufficient color contrast for text, muted labels, placeholders, and disabled states
- [ ] Long words, URLs, or table cells wrap or truncate cleanly without breaking containers

## Media & Interactive Elements
- [ ] All images load with the intended aspect ratio (no stretching, squishing, or broken icons)
- [ ] SVGs and icons are crisp and aligned with adjacent text
- [ ] Buttons and links have clear hover/focus states and adequate tap target size on mobile (`>= 44×44px`)
- [ ] Both light and dark mode (if supported) maintain readable contrast

## Runtime Health
- [ ] Zero uncaught JavaScript errors in the browser console
- [ ] Zero `404` failed network requests for CSS, JS, fonts, or images
